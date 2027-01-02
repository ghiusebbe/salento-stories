"""Le insegne di Tricase rifatte, ottava parte (ottantacinquesimo giro, gennaio 2027): il nome sta sull'oggetto, mai la targa col pupazzetto a lato.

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


def stella_(n, r, q):
    """Stella a n punte, raggio fuori r e dentro q."""
    return [((r if k % 2 == 0 else q) * math.cos(math.pi / 2 + math.pi * k / n), (r if k % 2 == 0 else q) * math.sin(math.pi / 2 + math.pi * k / n)) for k in range(2 * n)]


@insegna("tricase_celamiche_branca")
def f():
    """Regali: la brocca bianca, panciuta, col suo ramo blu. Chi rompe paga, ma prima chiede scusa."""
    strada((3.2, 1.6))
    bi = liscio(tinta("#f4f1e8"), .05, .97, .04)
    tubo([(1.02, .36, .080), (1.34, .44, .090), (1.45, .10, .090), (1.30, -.26, .080), (1.06, -.30, .080)], .050, bi)
    a = curva([(-1.02, -.62), (-1.24, -.28), (-1.22, .12), (-.90, .40), (-.62, .52), (-.66, .66), (-.98, .76), (-.20, .72), (.60, .72), (.66, .62), (.62, .50), (.92, .40), (1.22, .12), (1.24, -.28), (1.02, -.62)], False, 9)
    z = pannello(verso_su(a), bi, .150, .012, smusso=.065)
    sagomato([rett(2.00, .110, .04)], .140, bi, .012, .034, 0, -.670)
    bl = pittura("blu", .05)
    for y in (.500, .455):
        sagomato([rett(1.26 if y > .48 else 1.44, .016, .004)], .001, bl, z, .0002, 0, y)
    for s in (-1, 1):
        for k in range(7):
            x = s * (.18 + .125 * k)
            sagomato([goccia(x, -.400 - .004 * k, .130, .050, (50 if k % 2 else -50) if s > 0 else (130 if k % 2 else 230))], .001, bl, z, .0002)
        tubo([(s * .10, -.400, z), (s * 1.04, -.426, z)], .006, bl, morbido=False)
    sagomato([cerchio(.050, 20)], .001, pittura("giallo", .04), z, .0002, 0, -.400)
    piatta("Ceramiche", LOBSTER, 0, .250, z + .002, 1.50, .250, bl)
    piatta("BLANCA", ABRIL, 0, -.060, z + .002, 1.70, .290, bl)
    piatta("idee regalo", JOSEFINO, 0, -.545, z + .002, 1.00, .115, pittura("carminio", .04), peso=700)


@insegna("tricase_acdion")
def f():
    """Bazar: l'imbuto, che in casa serve una volta l'anno e quella volta non si trova. Qui ce n'è uno per corsia."""
    strada((3.2, 1.5))
    ro = liscio(col("carminio"), .1, .95, .04)
    a = verso_su(raccorda([(-1.30, .66), (.40, .34), (.62, .16), (1.44, .09), (1.47, -.11), (.62, -.16), (.40, -.34), (-1.30, -.66), (-1.30, .66)], .05)[:-1])
    z = pannello(a, ro, .140, .012, smusso=.050)
    sagomato([rett(.140, 1.420, .05)], .170, ro, .010, .046, -1.370, 0)
    for x, h in ((.52, .46), (.64, .31)):
        sagomato([rett(.030, h, .01)], .160, ro, .012, .010, x, 0)
    piatta("ACDION", TITAN, -.480, .090, z + .002, 1.36, .340, pittura("crema", .03))
    piatta("casalinghi · regali", JOSEFINO, -.480, -.200, z + .002, 1.40, .130, pittura("giallo", .03), peso=700)
    for x, y, q in ((1.30, -.28, .050), (1.36, -.44, .040)):
        sagomato([verso_su([(x + q * math.sin(t), y + q * 1.1 * math.cos(t) + .05 * max(0, math.cos(t)) ** 6) for t in [2 * math.pi * k / 40 for k in range(40)]])], .050, liscio(col("azzurro"), .03, 1., 0), .014, .020)


@insegna("tricase_il_vecchia_bottega")
def f():
    """Alimentari: lo scaffale dei barattoli, con le etichette scritte a mano. In quello in fondo nessuno guarda dal 1987."""
    strada((3.2, 1.6))
    le = vero("dark_wood", .8, luce=1.4)
    sagomato([rett(2.94, 1.52, .02)], .020, liscio(tinta("#2b1710"), .8, .1, .05), .010, .004)
    for s in (-1, 1):
        sagomato([rett(.080, 1.54, .01)], .150, le, .010, .012, s * 1.435, 0)
    C = ("#c2452d", "#d9a23a", "#5c7d3a", "#7a2f45", "#e0c27a", "#b5632a")
    E_ = ("sottoli", "miele", "capperi", "mostarda", "ceci", "fichi")
    for k in range(6):
        x = -1.130 + .452 * k
        sagomato([rett(.380, .480, .06)], .080, liscio(tinta(C[k]), .06, 1., .02), .034, .034, x, .430)
        sagomato([rett(.300, .090, .02)], .094, liscio(col("giallo") if k % 2 else col("carminio"), .2, .8, .03), .034, .016, x, .705)
        zt = pannello(spostata(rett(.300, .170, .01), x, .410, (-3, 2, 0, 4, -2, 3)[k]), liscio(col("crema"), .8, .1, .05), .004, .1142, smusso=.001)
        piatta(E_[k], CAVEAT, x, .410, zt, .260, .100, pittura("notte", .05), peso=700, gradi=(-3, 2, 0, 4, -2, 3)[k], grasso=.002)
    pannello(rett(2.86, .070, .01), le, .150, .012, y=.140, smusso=.012)
    z = pannello(rett(2.78, .800, .01), liscio(col("bosco"), .4, .5, .06), .080, .030, y=-.330, smusso=.012)
    piatta("La Vecchia", OLEO, -.0, -.140, z + .001, 1.60, .260, pittura("crema", .04))
    piatta("BOTTEGA", RYE, 0, -.410, z + .001, 1.90, .260, pittura("giallo", .04))
    piatta("prodotti tipici", JOSEFINO, 0, -.640, z + .001, 1.20, .120, pittura("crema", .04), peso=700)


@insegna("tricase_lemi_cozza_gin")
def f():
    """Ristorante: il gin tonic nel bicchierone, con le cozze al posto del ghiaccio. Il pepe era già compreso."""
    strada((3.2, 1.6))
    ve = liscio(tinta("#d8eef2"), .03, 1., 0)
    cx = -.960
    a = curva([(cx - .36, .74), (cx - .47, .42), (cx - .42, .06), (cx - .18, -.14), (cx + .18, -.14), (cx + .42, .06), (cx + .47, .42), (cx + .36, .74)], False, 9)
    z = pannello(verso_su(a), ve, .060, .012, smusso=.028)
    sagomato([verso_su(raccorda([(cx - .035, -.12), (cx + .035, -.12), (cx + .040, -.62), (cx + .34, -.72), (cx - .34, -.72), (cx - .040, -.62), (cx - .035, -.12)], .02)[:-1])], .060, ve, .014, .020)
    b = [(cx - .42, .44), (cx - .38, .09), (cx - .16, -.09), (cx + .16, -.09), (cx + .38, .09), (cx + .42, .44)]
    sagomato([verso_su(curva(b, False, 8))], .006, liscio(tinta("#a9dbe0"), .03, 1., 0), z - .002, .002)
    ne, ar = liscio((.045, .05, .075), .08, 1., .03), liscio(tinta("#e8893a"), .3, .6, .02)
    for k, (x, y, g) in enumerate(((-.20, .30, 30), (.19, .34, 140), (-.12, .09, -20), (.18, .10, 70), (.0, .47, 100))):
        sagomato([goccia(cx + x - .17 * math.cos(math.radians(g)), y - .17 * math.sin(math.radians(g)), .36, .190, g)], .060, ne, z + .002 + .010 * k, .024)
        if k in (1, 2):
            sagomato([goccia(cx + x - .12 * math.cos(math.radians(g)), y - .12 * math.sin(math.radians(g)), .24, .110, g)], .010, ar, z + .060 + .010 * k, .004)
    sagomato([cerchio(.170, 50)], .030, liscio(col("giallo"), .2, .7, .02), .016, .008, cx + .46, .640)
    zl = pannello([(x + cx + .46, y + .640) for x, y in cerchio(.140, 50)], liscio(col("crema"), .3, .6, 0), .004, .044, smusso=.001)
    for k in range(8):
        t = math.radians(22.5 + 45 * k)
        sagomato([verso_su([(cx + .46 + .025 * math.cos(t), .640 + .025 * math.sin(t)), (cx + .46 + .128 * math.cos(t - .30), .640 + .128 * math.sin(t - .30)), (cx + .46 + .128 * math.cos(t + .30), .640 + .128 * math.sin(t + .30))])], .003, liscio(col("limone"), .1, .9, 0), zl, .001)
    scritta("Lemì", LOBSTER, .600, .400, .012, 1.30, .460, liscio(col("petrolio"), .2, .7, .04), d=.040, smusso=.007)
    scritta("COZZA & GIN", ANTON, .600, -.050, .012, 1.60, .250, liscio(col("carminio"), .2, .7, .04), d=.036, smusso=.005)
    sul_muro("cucina salentina", JOSEFINO, .600, -.440, 1.60, .175, pittura("bordeaux", .05), peso=700)


@insegna("tricase_atlandide_il_paese_dei_gioch")
def f():
    """Giocattoli: la trottola che ha fatto il gorgo, e Atlantide è finita di sotto. Da allora si gioca sul tappeto."""
    strada((3.2, 1.6))
    ac = [liscio(tinta(c), .06, 1., .02) for c in ("#1f5f8f", "#2f83b5", "#5fb0d4", "#a8dbea")]
    for k, (a, b) in enumerate(((1.30, .190), (1.00, .140), (.70, .092), (.40, .050))):
        sagomato([[(x, y - .560) for x, y in ovale(a, b, 80)]], .020, ac[k], .012 + .016 * k, .007)
    le = vero("oak_veneer_01", .5, forza=.4, luce=1.2)
    sagomato([rett(.110, .260, .04)], .110, le, .050, .034, 0, .640)
    sagomato([cerchio(.085, 40)], .130, liscio(col("carminio"), .1, .9, .02), .046, .050, 0, .715)
    a = verso_su(curva([(0, .58), (.50, .54), (1.10, .40), (1.40, .18), (1.20, -.06), (.60, -.30), (.10, -.50), (0, -.60), (-.10, -.50), (-.60, -.30), (-1.20, -.06), (-1.40, .18), (-1.10, .40), (-.50, .54)], True, 9))
    z = pannello(a, liscio(col("giallo"), .08, .97, .03), .130, .080, smusso=.065)
    for y, h, c in ((.440, .050, "carminio"), (-.190, .050, "blu")):
        xs = [x for x, yy in a if abs(yy - y) < .03]
        w = max(xs) - min(xs) - .17
        sagomato([rett(w, h, .02)], .003, liscio(col(c), .1, .9, .02), z - .001, .001, 0, y)
    piatta("ATLANTIDE", LILITA, 0, .215, z + .002, 1.90, .300, pittura("blu", .03))
    piatta("il paese dei giochi", JOSEFINO, 0, -.065, z + .002, 1.40, .150, pittura("carminio", .03), peso=700)
    fe = metallo("alluminio", .1)
    sagomato([verso_su([(-.040, -.48), (.040, -.48), (0, -.60)])], .060, fe, .110, .010)
    for s in (-1, 1):
        tubo([(s * (1.10 + .034 * k), -.10 - .012 * k * (k * .06), .030) for k in range(9)], .012, ac[2])


@insegna("tricase_giglio_blu")
def f():
    """Fiori: il giglio blu, aperto. Di blu in natura non ce n'è: questo l'hanno convinto loro."""
    strada((3.2, 1.6))
    bl = [liscio(tinta(c), .3, .6, .02) for c in ("#2c49b8", "#4f74dd")]
    cx, cy = -.840, .160
    tubo([(cx, cy, .030), (cx + .06, -.40, .030), (cx + .02, -.76, .030)], .026, liscio(col("bosco"), .4, .5, .03))
    for g, l in ((150, .46), (28, .44)):
        sagomato([goccia(cx + .04, -.560, l, .130, g)], .018, liscio(col("verde"), .4, .5, .03), .014, .006)
    for j in range(6):
        g = 90 + 60 * j
        t = math.radians(g)
        L = .60 if j % 2 == 0 else .58
        w = .125 if j % 2 == 0 else .165
        b = [(L * s, w * math.sin(math.pi * s ** .8) * (1 + .05 * math.sin(14 * s))) for s in [k / 24 for k in range(25)]]
        p = b + [(x, -y) for x, y in b[::-1][1:-1]]
        z0 = .034 + (.016 if j % 2 == 0 else 0) + .001 * j
        sagomato([spostata(verso_su(p), cx, cy, g)], .018, bl[j % 2], z0, .007)
        tubo([(cx + .08 * math.cos(t), cy + .08 * math.sin(t), z0 + .018), (cx + L * .86 * math.cos(t), cy + L * .86 * math.sin(t), z0 + .017)], .009, bl[1 - j % 2], morbido=False)
        t2 = t + .5
        tubo([(cx, cy, .070), (cx + .14 * math.cos(t2), cy + .14 * math.sin(t2), .110), (cx + .25 * math.cos(t2), cy + .25 * math.sin(t2), .100)], .007, liscio(tinta("#d8e8b0"), .4, .5, 0))
        sagomato([spostata(ovale(.040, .016, 16), cx + .26 * math.cos(t2), cy + .26 * math.sin(t2), math.degrees(t2) + 90)], .020, liscio(tinta("#c96a1e"), .8, .1, 0), .092, .007)
    scritta("Giglio", LOBSTER, .640, .330, .012, 1.40, .440, liscio(col("blu"), .2, .7, .04), d=.040, smusso=.007)
    scritta("Blu", LOBSTER, .640, -.120, .012, 1.00, .420, liscio(col("blu"), .2, .7, .04), d=.040, smusso=.007)
    sul_muro("fiori · piante", JOSEFINO, .640, -.560, 1.40, .190, pittura("bosco", .05), peso=700)


@insegna("tricase_tigoto")
def f():
    """Profumeria: il flaconcino del detersivo col manico, formato caserma. Il tappo è anche il misurino, e nessuno lo usa."""
    strada((3.2, 1.6))
    vi = liscio(col("viola"), .12, .9, .04)
    a = verso_su(raccorda([(-1.40, -.72), (-1.40, .18), (-1.06, .44), (.70, .50), (1.20, .30), (1.40, .0), (1.40, -.72), (-1.40, -.72)], .16)[:-1])
    buco = [(x + 1.06, y - .130) for x, y in rett(.240, .560, .11)]
    sagomato([a, buco[::-1]], .140, vi, .012, .050)
    z = .152
    sagomato([rett(.440, .120, .03)], .120, vi, .014, .030, -.700, .470)
    sagomato([rett(.460, .280, .05)], .150, liscio(col("giallo"), .12, .9, .03), .012, .040, -.700, .620)
    for k in range(7):
        sagomato([rett(.014, .220, .004)], .004, liscio(tinta("#c98f1a"), .3, .6, .03), .160, .001, -.880 + .060 * k, .615)
    zt = pannello([(x - .300, y - .130) for x, y in ovale(1.000, .480, 90)], liscio(col("crema"), .3, .6, .03), .006, z - .001, smusso=.002)
    piatta("Tigotò", FREDOKA, -.300, -.020, zt, 1.50, .400, pittura("viola", .02))
    piatta("cosmesi · casa", JOSEFINO, -.300, -.370, zt, 1.10, .135, pittura("carminio", .02), peso=700)


@insegna("tricase_maru")
def f():
    """Lavanderia: la cesta dei panni che trabocca. Chi la svuota? Si gioca a carte, e perde sempre lo stesso."""
    strada((3.2, 1.6))
    P = (("carminio", -.96, .36, .34, .24), ("azzurro", -.46, .44, .40, .28), ("giallo", .10, .46, .38, .26), ("bianco", .58, .42, .40, .28), ("fucsia", 1.02, .34, .32, .24), ("petrolio", -.20, .58, .30, .18), ("bianco", -.72, .56, .26, .16), ("viola", .40, .62, .26, .14))
    r = random.Random(15)
    for k, (c, x, y, a, b) in enumerate(P):
        p = [(x + a * (1 + r.uniform(-.14, .14)) * math.cos(2 * math.pi * j / 11), y + b * (1 + r.uniform(-.14, .10)) * math.sin(2 * math.pi * j / 11)) for j in range(11)]
        m = stoffa(c, .05, .03)
        sagomato([verso_su(curva(p, True, 6))], .070, m, .012 + .011 * ((k * 3) % 8), .032)
    sagomato([verso_su(raccorda([(-1.12, .30), (-1.44, -.10), (-1.36, -.30), (-1.24, -.26), (-1.16, -.02), (-.94, .26), (-1.12, .30)], .05)[:-1])], .050, stoffa("bianco", .05, .03), .176, .018)
    ce = liscio(col("petrolio"), .15, .85, .04)
    z = pannello(verso_su([(-1.38, .26), (1.38, .26), (1.18, -.74), (-1.18, -.74)]), ce, .140, .012, smusso=.030)
    sagomato([rett(2.90, .120, .05)], .165, ce, .010, .040, 0, .240)
    bu = liscio(tinta("#123c42"), .8, .1, 0)
    for j in range(2):
        y = .110 if j == 0 else -.650
        for k in range(17):
            x = -1.04 + .130 * k
            sagomato([rett(.056, .090, .026)], .002, bu, z - .001, .0004, x, y)
    piatta("Marù", PACIFICO, .060, -.160, z + .002, 1.40, .400, pittura("crema", .03))
    piatta("lavanderia · stireria", JOSEFINO, .060, -.490, z + .002, 1.70, .135, pittura("giallo", .03), peso=700)


@insegna("tricase_intino_gastronomia")
def f():
    """Rosticceria: la vaschetta d'alluminio col coperchio di cartone, scritto a penna. Si scalda a 180, dura fino a lunedì."""
    strada((3.2, 1.5))
    al = metallo("alluminio", .22, .1, .3)
    a = rett(2.94, 1.40, .18)
    sagomato([a], .060, al, .012, .014)
    for k in range(64):
        t = 2 * math.pi * k / 64
        x = 1.43 * math.copysign(abs(math.cos(t)) ** .36, math.cos(t))
        y = .66 * math.copysign(abs(math.sin(t)) ** .36, math.sin(t))
        sagomato([ovale(.030, .018, 12)], .014, al, .068, .006, x, y, math.degrees(math.atan2(y * 2.2, x)))
    z = pannello(rett(2.66, 1.14, .12), liscio(tinta("#f5f0e2"), .7, .2, .05), .012, .070, smusso=.003)
    for s in (-1, 1):
        sagomato([rett(.220, .050, .01)], .030, al, .070, .008, s * .80, .600)
        sagomato([rett(.220, .050, .01)], .030, al, .070, .008, s * .80, -.600)
    sagomato([largo_(rett(2.66, 1.14, .12), -.050), largo_(rett(2.66, 1.14, .12), -.064)[::-1]], .001, pittura("carminio", .05), z, .0002)
    piatta("Intino", KAUSHAN, 0, .230, z + .001, 1.50, .400, pittura("blu", .03))
    piatta("GASTRONOMIA", STAAT, 0, -.095, z + .001, 1.70, .200, pittura("carminio", .03))
    piatta("pizze · rustici · panzerotti", CAVEAT, 0, -.350, z + .001, 1.80, .170, pittura("blu", .03), peso=700, grasso=.003)


@insegna("tricase_sakula")
def f():
    """Ristorante: la lanterna di carta col ramo di ciliegio. A Pasquetta i petali finiscono nella pasta al forno."""
    strada((3.2, 1.6))
    ne = liscio((.06, .05, .05), .25, .8, .03)
    a = [(1.18 * math.copysign(abs(math.cos(t)) ** .72, math.cos(t)), -.080 + .500 * math.copysign(abs(math.sin(t)) ** .80, math.sin(t))) for t in [2 * math.pi * k / 110 for k in range(110)]]
    z = pannello(a, liscio(tinta("#c9283a"), .6, .3, .03), .120, .020, smusso=.055)
    for k in range(7):
        y = -.080 + .125 * (k - 3)
        w = 1.14 * max(0, 1 - (abs(y + .080) / .500) ** 2.5) ** .36
        tubo([(-w, y, z - .016), (-w * .8, y, z), (w * .8, y, z), (w, y, z - .016)], .0045, liscio(tinta("#8f1826"), .6, .3, 0))
    for y, w in ((.440, 1.20), (-.600, 1.20)):
        sagomato([rett(w, .110, .03)], .130, ne, .016, .028, 0, y)
    tubo([(0, -.64, .070), (0, -.76, .070)], .020, corda_((.85, .62, .16)))
    piatta("SAKURA", YESEVA, 0, .060, z + .006, 1.70, .310, pittura("crema", .03))
    piatta("cucina salentina", JOSEFINO, 0, -.270, z + .006, 1.40, .140, pittura("giallo", .03), peso=700)
    le = liscio(tinta("#4b2c1f"), .8, .1, .05)
    tubo([(-1.47, .42, .050), (-1.10, .60, .060), (-.40, .66, .060), (.30, .62, .060), (1.00, .72, .050), (1.46, .60, .050)], .024, le)
    tubo([(-1.10, .60, .060), (-1.34, .20, .050), (-1.40, -.10, .046)], .015, le)
    tubo([(1.00, .70, .050), (1.34, .34, .050), (1.38, .06, .046)], .015, le)
    pe = [liscio(tinta(c), .5, .4, .01) for c in ("#f7c3d2", "#fbe3ea", "#f09ab4")]
    for k, (x, y, q) in enumerate(((-1.30, .52, .080), (-.96, .64, .070), (-.62, .68, .080), (-.22, .66, .060), (.52, .66, .070), (.84, .70, .060), (1.22, .66, .080), (1.38, .44, .070), (1.36, .12, .060), (-1.36, .16, .070), (-1.40, -.12, .060), (1.30, .30, .050))):
        for j in range(5):
            g = 72 * j + 23 * k
            sagomato([ovale(q * .56, q * .46, 18)], .014, pe[k % 3], .090 + .0015 * j, .005, x + q * .56 * math.cos(math.radians(g)), y + q * .56 * math.sin(math.radians(g)), g)
        borchia(x, y, .102, q * .22, liscio(tinta("#c2355a"), .4, .5, 0))


@insegna("tricase_l_s_minimalket")
def f():
    """Market: la tessera dei bollini, quasi piena. Ne manca uno per la padella, e la raccolta è finita ieri."""
    strada((3.2, 1.6))
    sagomato([spostata(rett(2.86, 1.40, .06), 0, 0, 1.2)], .010, liscio(tinta("#b9c9c4"), .7, .2, .05), .010, .003)
    z = pannello(rett(2.86, 1.40, .06), liscio(col("crema"), .6, .3, .05), .016, .020, smusso=.004)
    zt = pannello(rett(2.86, .600, .06), liscio(col("petrolio"), .3, .6, .04), .004, z, y=.400, smusso=.001)
    piatta("L&S", BOWLBY, -.880, .400, zt, .90, .330, pittura("giallo", .03))
    piatta("MINIMARKET", ALFA, .490, .480, zt, 1.60, .210, pittura("crema", .03))
    piatta("alimentari · casa", JOSEFINO, .490, .245, zt, 1.30, .135, pittura("giallo", .03), peso=700)
    r = random.Random(8)
    for j in range(2):
        for k in range(6):
            x, y = -1.150 + .460 * k, -.110 - .340 * j
            sagomato([[(a + x, b + y) for a, b in cerchio(.140, 40)], [(a + x, b + y) for a, b in cerchio(.130, 40)][::-1]], .001, pittura("ardesia", .05), z, .0002)
            if (j, k) == (1, 5):
                piatta("12", OSWALD, x, y, z, None, .110, pittura("ardesia", .1), peso=700)
                continue
            dx, dy, g = r.uniform(-.018, .018), r.uniform(-.016, .016), r.uniform(-24, 24)
            zb = pannello(spostata(verso_su([((.138 if i % 2 else .122) * math.cos(math.pi * i / 16), (.138 if i % 2 else .122) * math.sin(math.pi * i / 16)) for i in range(32)]), x + dx, y + dy, g), liscio(col("carminio"), .3, .6, .03), .005, z + .001, smusso=.001)
            sagomato([spostata(stella_(5, .080, .036), x + dx, y + dy, g)], .002, pittura("giallo", .03), zb, .0004)


@insegna("tricase_salumeria_panetteria_da_andl")
def f():
    """Salumeria e panetteria: il pacchetto di carta paglia legato con lo spago, e la matita del conto infilata. Fatto a mente, e torna."""
    strada((3.2, 1.1))
    ca = granuloso((.86, .70, .42), (.72, .54, .28), 50, .006, .9)
    sagomato([verso_su([(-1.44, .36), (-1.10, .47), (-1.10, -.47), (-1.44, -.40)])], .050, ca, .012, .016)
    sagomato([verso_su([(1.44, .40), (1.10, .47), (1.10, -.47), (1.44, -.34)])], .050, ca, .012, .016)
    z = pannello(rett(2.44, 1.00, .05), ca, .130, .012, smusso=.040)
    sagomato([verso_su([(-1.20, .46), (1.20, .46), (1.20, .30), (.10, .38), (-1.20, .33)])], .006, ca, z - .002, .002)
    sp = corda_((.96, .92, .80))
    for x in (-.980, .980):
        tubo([(x, .51, .060), (x, .46, z + .004), (x, 0, z + .012), (x, -.46, z + .004), (x, -.51, .060)], .014, sp)
    tubo([(-1.24, .395, .080), (-1.18, .395, z + .006), (1.18, .395, z + .010), (1.24, .395, .080)], .014, sp)
    for s in (-1, 1):
        tubo([(.98, .395, z + .020), (.98 + s * .12, .47, z + .034), (.98 + s * .20, .42, z + .030), (.98 + s * .11, .36, z + .030), (.98, .395, z + .022)], .013, sp)
    piatta("SALUMERIA", OSWALD, -.440, .220, z + .001, .86, .140, pittura("bordeaux", .05), peso=700)
    piatta("PANETTERIA", OSWALD, .440, .220, z + .001, .86, .140, pittura("bordeaux", .05), peso=700)
    piatta("da Andlea", LOBSTER, 0, -.070, z + .001, 1.60, .300, pittura("bosco", .05))
    gi = liscio(col("giallo"), .2, .8, .04)
    sagomato([spostata(rett(1.50, .060, .008), .060, -.370, 2)], .050, gi, z + .002, .012)
    p = lambda a, b: (.060 + a * math.cos(math.radians(2)) - b * math.sin(math.radians(2)), -.370 + a * math.sin(math.radians(2)) + b * math.cos(math.radians(2)))
    sagomato([verso_su([p(.75, -.030), p(.75, .030), p(.90, .004), p(.90, -.004)])], .034, liscio(tinta("#e6c79a"), .7, .2, .03), z + .006, .008)
    sagomato([verso_su([p(.86, -.012), p(.86, .012), p(.91, 0)])], .040, liscio((.06, .05, .05), .5, .4, 0), z + .006, .004)
    sagomato([verso_su([p(-.75, -.032), p(-.75, .032), p(-.86, .030), p(-.86, -.030)])], .052, liscio(col("rosa"), .6, .3, .03), z + .002, .012)


@insegna("tricase_lu_stricaduru")
def f():
    """Lavanderia: la tinozza di zinco con la schiuma, e una camicia che prova a scappare."""
    strada((3.2, 1.6))
    zi = metallo("alluminio", .28, .2, .5)
    sc = [liscio(tinta(c), .2, .7, 0) for c in ("#ffffff", "#eef7fb", "#dfeff6")]
    st = stoffa("celeste", .05, .02)
    sagomato([verso_su(curva([(.56, .30), (.70, .62), (.96, .74), (1.14, .60), (1.42, .40), (1.40, .06), (1.24, .0), (1.20, .22), (1.10, .30)], True, 6))], .050, st, .176, .018)
    for k in range(40):
        x = -1.10 + 2.10 * ((k * .618) % 1)
        y = .290 + .30 * (1 - (x / 1.3) ** 2) * ((k * .382) % 1)
        q = .060 + .100 * ((k * .27) % 1)
        sagomato([cerchio(q, 26)], .040 + q * .5, sc[k % 3], .014 + .002 * (k % 13), q * .34, x, y)
    z = pannello(verso_su(raccorda([(-1.36, .24), (1.36, .24), (1.14, -.72), (-1.14, -.72), (-1.36, .24)], .05)[:-1]), zi, .140, .012, smusso=.030)
    sagomato([rett(2.84, .090, .04)], .170, zi, .010, .036, 0, .230)
    for y, w in ((.060, 2.62), (-.600, 2.34)):
        sagomato([rett(w, .030, .01)], .152, zi, .012, .008, 0, y)
    for s in (-1, 1):
        tubo([(s * 1.30, .14, .110), (s * 1.44, .10, .120), (s * 1.43, -.12, .120), (s * 1.24, -.10, .110)], .020, zi)
    zt = pannello(rett(2.06, .540, .05), liscio(col("blu"), .25, .7, .05), .008, z, y=-.270, smusso=.002)
    piatta("Lu Stricaturu", LOBSTER, 0, -.190, zt, 1.80, .290, pittura("crema", .03))
    piatta("lavanderia · stireria", JOSEFINO, 0, -.430, zt, 1.50, .115, pittura("giallo", .03), peso=700)


@insegna("tricase_clazy_bar")
def f():
    """Caffè: il cappello di Napoleone. Chi entra dicendo di essere lui ha il macchiato offerto: siamo già a undici."""
    strada((3.2, 1.6))
    ne = liscio(tinta("#22283a"), .6, .4, .04)
    a = verso_su(curva([(-1.46, -.30), (-1.16, -.02), (-.70, .40), (-.30, .66), (0, .74), (.30, .66), (.70, .40), (1.16, -.02), (1.46, -.30), (1.34, -.46), (.90, -.36), (0, -.28), (-.90, -.36), (-1.34, -.46)], True, 9))
    z = pannello(a, ne, .110, .012, smusso=.040)
    c = curva([(-1.40, -.30), (-1.12, -.04), (-.68, .36), (-.28, .61), (0, .69), (.28, .61), (.68, .36), (1.12, -.04), (1.40, -.30)], False, 9)
    tubo([(x, y, z - .010) for x, y in c], .020, metallo("oro", .14))
    for q, col_, d in ((.120, "carminio", .014), (.086, "bianco", .020), (.050, "blu", .026)):
        sagomato([cerchio(q, 40)], d, liscio(col(col_), .4, .5, .02), z - .002, .003, 0, .500)
    piatta("Crazy", LOBSTER, -.0, .200, z + .002, 1.10, .340, pittura("crema", .03))
    piatta("BAR", ALFA, 0, -.120, z + .002, .76, .220, pittura("giallo", .03))
    sul_muro("caffè · cornetti · pasticciotti", JOSEFINO, 0, -.630, 2.60, .170, pittura("bordeaux", .05), peso=700)


@insegna("tricase_ai_due_mali")
def f():
    """Pescheria: l'Adriatico e lo Ionio che si vengono incontro. Il pesce nuota in mezzo, per non fare torti."""
    strada((3.2, 1.6))
    def onda_(s, c1, c2, z0):
        p = [(-1.46, -.72), (-1.46, .10), (-1.20, .44), (-.86, .64), (-.50, .68), (-.20, .56), (-.06, .32), (-.14, .14), (-.30, .12), (-.36, .24), (-.30, .32), (-.44, .38), (-.58, .22), (-.52, -.02), (-.30, -.24), (.02, -.44), (.04, -.72)]
        b = curva(p, False, 8)
        a = verso_su([(s * x, y) for x, y in b])
        z = pannello(a, liscio(tinta(c1), .08, .95, .02), .090, z0, smusso=.034)
        sc = liscio(tinta("#f2fbfd"), .3, .6, 0)
        cr = curva([(-1.30, .33), (-.86, .64), (-.50, .68), (-.20, .56), (-.06, .32), (-.14, .14), (-.30, .12)], False, 9)
        for k, (x, y) in enumerate(cr[::3]):
            sagomato([cerchio(.046 + .018 * (k % 3), 20)], .060, sc, z0 + .050 + .0015 * (k % 5), .026, s * x, y)
        return z
    z1 = onda_(-1, "#2f9a8f", "", .012)
    z2 = onda_(1, "#2b6fc0", "", .020)
    piatta("AI DUE", LILITA, -.930, .150, z2 + .002, .70, .200, pittura("crema", .02))
    piatta("MARI", LILITA, .930, .150, z1 + .002, .70, .230, pittura("crema", .02))
    piatta("Ionio", CAVEAT, -.960, -.120, z2 + .002, .46, .130, pittura("crema", .05), peso=700, grasso=.003)
    piatta("Adriatico", CAVEAT, .960, -.120, z1 + .002, .70, .130, pittura("crema", .05), peso=700, grasso=.003)
    zt = pannello(rett(2.50, .260, .05), liscio(col("crema"), .3, .6, .03), .020, .124, y=-.560, smusso=.006)
    piatta("pesce fresco", JOSEFINO, 0, -.560, zt, 1.60, .180, pittura("blu", .03), peso=700)


costruisci_tutte()
