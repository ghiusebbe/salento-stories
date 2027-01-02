"""Le insegne di Nardò, ottava parte (novantatreesimo giro, gennaio 2027): il nome sta sull'oggetto, mai la targa col pupazzetto a lato.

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


@insegna("nardo_frutto_fiorito")
def f():
    """Fiori: l'avocado tagliato a metà, e il nocciolo che si è deciso a fiorire. Tre mesi nel bicchiere, ma ne valeva la pena."""
    strada((3.2, 1.6))
    a = curva([(-1.42, -.10), (-1.20, .36), (-.60, .56), (.20, .50), (.90, .32), (1.36, .12), (1.46, -.12), (1.30, -.36), (.80, -.50), (.10, -.66), (-.60, -.70), (-1.20, -.50)], True, 9)
    a = verso_su(a)
    z = pannello(a, granuloso((.10, .18, .07), (.06, .11, .04), 30, .012, .8), .100, .012, smusso=.045)
    b = largo_(a, -.065)
    zc = pannello(b, liscio(tinta("#9dbb4a"), .4, .5, .02), .010, z - .004, smusso=.004)
    zd = pannello(largo_(b, -.070), liscio(tinta("#eee6a0"), .4, .5, .02), .006, zc - .002, smusso=.004)
    sagomato([cerchio(.300, 70)], .100, liscio(tinta("#7a4726"), .25, .7, .03), zd - .002, .070, -.880, -.090)
    tubo([(-.88, .10, zd + .08), (-.92, .32, zd + .08), (-.86, .50, zd + .08)], .022, liscio(col("verde"), .4, .5, 0))
    for x, y, g in ((-.90, .26, 25), (-.90, .30, 165)):
        sagomato([goccia(x, y, .30, .150, g)], .014, liscio(col("verde"), .4, .5, 0), zd + .085 + .0002 * g, .004)
    for k in range(7):
        sagomato([goccia(-.86, .53, .215, .150, 360 / 7 * k + 12)], .016, liscio(col("fucsia"), .5, .4, .01), zd + .10 + .003 * (k % 2) + .0004 * k, .005)
    borchia(-.86, .53, zd + .120, .062, liscio(col("giallo"), .5, .4, 0))
    piatta("Frutto Fiorito", LOBSTER, .330, .020, zd + .001, 1.66, .340, pittura("bosco", .03))
    piatta("fiori · piante", JOSEFINO, .300, -.290, zd + .001, 1.10, .160, pittura("carminio", .03), peso=700)


@insegna("nardo_danielina")
def f():
    """Profumeria: il naso di Danielina, che sente da qui che cosa vi siete messi stamattina. E anche quanto."""
    strada((3.2, 1.6))
    pe = liscio(tinta("#e9b690"), .45, .5, .03)
    a = curva([(-1.02, .74), (-.90, .36), (-.66, .0), (-.40, -.26), (-.34, -.46), (-.50, -.62), (-.74, -.60), (-.92, -.70), (-1.14, -.70), (-1.28, -.58), (-1.40, -.52), (-1.44, -.30), (-1.34, .10), (-1.30, .50), (-1.28, .74)], True, 9)
    z = pannello(verso_su(a), pe, .130, .012, smusso=.060)
    sagomato([ovale(.135, .060, 40)], .004, liscio(tinta("#7a3f2c"), .8, .1, 0), z - .020, .001, -.800, -.600, -14)
    tubo([(-1.10, -.56, z - .016), (-1.20, -.40, z - .002), (-1.14, -.24, z - .002), (-1.00, -.20, z - .002)], .010, liscio(tinta("#c88a66"), .5, .4, 0))
    sc = ("fucsia", "viola", "petrolio")
    for k, c in enumerate(sc):
        p = [(1.44 - .30 * t * 1.0 - 1.60 * t, -.480 - .100 * k + .050 * math.sin(7 * t + k)) for t in [j / 20 for j in range(21)]]
        tubo([(x, y, .030) for x, y in p if x > -.30 + .1 * k], .016, liscio(col(c), .3, .6, 0))
    scritta("Danielina", LOBSTER, .560, .400, .012, 1.74, .470, liscio(col("viola"), .2, .7, .04), d=.042, smusso=.007)
    sul_muro("cosmesi", JOSEFINO, .560, .010, .94, .200, pittura("petrolio", .05), peso=700)
    sul_muro("profumi", JOSEFINO, .560, -.260, .94, .200, pittura("petrolio", .05), peso=700)


@insegna("nardo_pizza_regionale")
def f():
    """Pizzeria: la pizza a forma di Puglia, cotta in un forno lungo quattrocento chilometri. Il tacco è l'ultimo morso, il migliore."""
    strada((3.2, 1.6))
    p = [(-1.34, .30), (-1.30, .50), (-1.08, .62), (-.84, .60), (-.62, .70), (-.46, .58), (-.56, .42), (-.72, .32), (-.44, .20), (-.06, .10), (.30, -.04), (.66, -.16), (.94, -.30), (1.20, -.46), (1.38, -.62), (1.28, -.74), (1.10, -.72), (1.00, -.56), (.80, -.48), (.52, -.44), (.30, -.34), (.10, -.38), (-.12, -.30), (-.36, -.16), (-.60, -.18), (-.84, -.02), (-1.10, .06)]
    p = [(x * 1.04, y * 1.0) for x, y in p]
    a = verso_su(curva(p, True, 5))
    z = pannello(a, granuloso((.88, .62, .30), (.66, .40, .14), 14, .014, .8), .100, .012, smusso=.045)
    zs = pannello(largo_(a, -.060), liscio(tinta("#c8351c"), .3, .6, .03), .008, z - .008, smusso=.003)
    r = random.Random(3)
    for x, y in ((-1.10, .36), (-.80, .48), (-.62, .10), (-.20, -.06), (.20, -.18), (.60, -.30), (.96, -.43), (1.22, -.62), (-.90, .18), (-.60, .60)):
        q = .060 + .020 * r.random()
        sagomato([verso_su(curva([(x + q * r.uniform(.8, 1.2) * math.cos(k), y + q * .8 * r.uniform(.8, 1.2) * math.sin(k)) for k in [2 * math.pi * j / 8 for j in range(8)]], True, 4))], .012, liscio(tinta("#fff6e0"), .35, .6, .01), zs - .001, .004)
    for x, y, g in ((-.96, .46, 20), (-.36, .05, 160), (.42, -.22, 40), (1.06, -.50, 200)):
        sagomato([goccia(x, y, .14, .075, g)], .008, liscio(col("verde"), .4, .5, 0), zs + .014, .002)
    for x, y in ((-.72, .44), (-.02, -.16), (.80, -.36), (-1.20, .26)):
        borchia(x, y, zs, .030, liscio((.10, .08, .12), .15, .9, 0))
    scritta("Pizza", LOBSTER, .560, .530, .012, .96, .340, liscio(col("carminio"), .2, .7, .04), d=.040, smusso=.006)
    scritta("Regionale", LOBSTER, .860, .190, .012, 1.16, .320, liscio(col("carminio"), .2, .7, .04), d=.040, smusso=.006)
    sul_muro("pizza al metro", JOSEFINO, -.680, -.480, 1.40, .190, pittura("bosco", .05), peso=700)
    sul_muro("asporto", JOSEFINO, -.680, -.690, .76, .150, pittura("bosco", .05), peso=700)


@insegna("nardo_capodanno")
def f():
    """Bar: la lingua di Menelicche, quella che si srotola e fischia. Qui è Capodanno tutto l'anno, anche per i vicini."""
    strada((3.2, 1.3))
    C = ("fucsia", "giallo", "petrolio", "arancio", "viola")
    b = rett(2.36, .460, .012)
    b = [(x + .160, y + .080) for x, y in b]
    vi = liscio(col("viola"), .6, .3, .03)
    z = pannello(b, vi, .030, .060, smusso=.006)
    for s in (-1, 1):
        ritaglia([[(x + .16, y + .08 + s * .195) for x, y in rett(2.36, .050, .002)]], b, pittura("giallo", .03), z, .0006, -.006)
    for k in range(4):
        q = .300 - .065 * k
        sagomato([cerchio(q, 50), cerchio(q - .026, 50)[::-1]], .060, vi if k % 2 == 0 else liscio(col("giallo"), .6, .3, .02), .045, .006, 1.170, .080 + .09 - .010 * k)
    sagomato([verso_su([(-1.47, .00), (-1.16, -.06), (-.98, -.15), (-.98, .31), (-1.16, .22), (-1.47, .16)])], .100, liscio(col("fucsia"), .25, .7, .02), .030, .036)
    sagomato([rett(.100, .500, .02)], .120, metallo("oro", .1), .024, .020, -.990, .080)
    piatta("CAPODANNO", BUNGEE, .020, .080, z + .002, 1.76, .260, pittura("crema", .03))
    r = random.Random(8)
    for k in range(54):
        x, y = r.uniform(-1.44, 1.44), r.choice((r.uniform(.40, .58), r.uniform(-.58, -.24)))
        if y < -.2 and abs(x) < 1.06 and y < -.30:
            continue
        sagomato([rett(.050, .034, .004)], .004, liscio(col(C[k % 5]), .6, .3, 0), .012 + .0001 * k, .001, x, y, r.uniform(0, 180))
    sul_muro("caffè in ghiaccio · panini", JOSEFINO, 0, -.440, 2.00, .180, pittura("bordeaux", .05), peso=700)


@insegna("nardo_nerito")
def f():
    """Panificio: la puccia dimenticata nel forno. Nerito s'era messo a guardare la partita, e da allora la chiamano così."""
    strada((3.2, 1.5))
    a = [(1.30 * math.cos(t) * (1 + .015 * math.sin(5 * t)), .520 * math.sin(t) * (1 + .03 * math.cos(3 * t)) - .020) for t in [2 * math.pi * k / 100 for k in range(100)]]
    z = pannello(verso_su(a), granuloso((.085, .065, .055), (.035, .028, .025), 16, .020, .85), .150, .012, smusso=.080)
    for x, y, g in ((-1.00, .10, 70), (1.00, .06, 110), (-.82, -.24, 30), (.86, -.24, 150)):
        sagomato([goccia(x - .1 * math.cos(math.radians(g)), y - .1 * math.sin(math.radians(g)), .24, .050, g)], .004, liscio(tinta("#d9a05a"), .8, .1, .02), z - .004, .001)
    r = random.Random(2)
    for k in range(70):
        x, y = r.gauss(0, .55), r.gauss(.30, .07)
        if x * x / 1.3 + (y + .02) ** 2 / .20 < .8:
            borchia(x, y, z - .002, r.uniform(.006, .014), liscio(col("bianco"), .95, 0, 0))
    piatta("Nerito", LOBSTER, 0, .030, z + .002, 1.40, .440, pittura("crema", .04))
    piatta("puccia · pizzi · friselle", JOSEFINO, 0, -.290, z + .002, 1.30, .125, pittura("giallo", .03), peso=700)
    fu = liscio(tinta("#8b8580"), .9, .1, .02)
    for x in (-.50, .0, .50):
        tubo([(x, .48, .030), (x + .07, .55, .030), (x - .04, .62, .030), (x + .04, .70, .030)], .020, fu)


@insegna("nardo_bombolone")
def f():
    """Abbigliamento: il piumino rosso a salsicciotti. Chi lo mette sembra un bombolone, però caldo fino a maggio."""
    strada((3.2, 1.6))
    ro, sc = liscio(col("carminio"), .30, .65, .02), liscio(tinta("#7c1520"), .35, .6, .02)
    for s in (-1, 1):
        for k in range(5):
            t = k / 4
            x, y = s * (.86 + .48 * t), .40 - .80 * t
            sagomato([ovale(.230, .135, 40)], .130, ro if k % 2 == 0 else sc, .016 + .002 * k, .060, x, y, s * -24)
        sagomato([rett(.300, .100, .04)], .110, liscio((.06, .05, .06), .7, .2, .02), .014, .030, s * 1.390, -.540, s * -24)
    for k in range(4):
        w = (1.56, 1.84, 1.90, 1.84)[k]
        sagomato([rett(w, .350, .165)], .170, ro, .030 + .003 * k, .085, 0, .440 - .320 * k)
    sagomato([rett(.860, .190, .09)], .200, sc, .040, .070, 0, .680)
    z = .030 + .170 + .010
    piatta("Bombolone", LILITA, 0, .135, z + .006, 1.58, .270, pittura("crema", .02))
    piatta("moda · accessori", JOSEFINO, 0, -.200, z + .006, 1.50, .190, pittura("giallo", .02), peso=700)


@insegna("nardo_santo_rosmarino")
def f():
    """Pizzeria: il rametto di rosmarino con l'aureola. Ha fatto il miracolo: la patata, prima di lui, non sapeva di niente."""
    strada((3.2, 1.6))
    tubo([(-1.44, -.16, .050), (-.60, -.04, .055), (.30, -.02, .055), (.96, .10, .050), (1.20, .26, .045)], .030, vero("rough_wood", .3, luce=.7))
    ve = [liscio(tinta(c), .55, .4, .02) for c in ("#3f6b3a", "#55824a", "#2f5430")]
    for k in range(44):
        t = k / 43
        x = -1.20 + 2.34 * t
        y = -.13 + .12 * min(1, t * 2.2) + (.28 * max(0, t - .72) / .28 if t > .72 else 0)
        for s in (-1, 1):
            g = s * (62 - 20 * t) + (30 * max(0, t - .7) / .3)
            l = .30 - .10 * t
            sagomato([goccia(x, y, l, .052, g)], .022, ve[(k + s) % 3], .020 + .0016 * (k % 5) + .001 * (s > 0), .006)
    for x, y in ((-.66, .26), (-.30, -.33), (.40, .28), (.74, -.20)):
        for d in range(4):
            sagomato([goccia(x, y, .080, .060, 90 * d + 45)], .010, liscio(col("lilla"), .5, .4, 0), .075 + .0006 * d, .003)
        borchia(x, y, .084, .016, liscio(col("viola"), .4, .5, 0))
    oro = metallo("oro", .08)
    tubo([(1.22 + .215 * math.cos(t), .590 + .075 * math.sin(t), .100) for t in [2 * math.pi * k / 40 for k in range(40)]], .020, oro, True)
    zt = pannello(rett(1.90, .330, .165), liscio(col("crema"), .4, .5, .02), .024, .088, x=-.180, y=-.030, smusso=.008)
    piatta("Santo Rosmarino", LOBSTER, -.180, -.025, zt + .001, 1.60, .260, pittura("bosco", .03))
    sul_muro("pizze · calzoni", JOSEFINO, -.180, -.580, 1.80, .240, pittura("carminio", .05), peso=700)


@insegna("nardo_la_biro_blu")
def f():
    """Cartoleria: la biro trasparente, col tappo mangiucchiato. L'inchiostro è a metà, ma il tappo è del compagno di banco."""
    strada((3.2, 1.0))
    bl, tr = liscio(tinta("#1c3f9a"), .12, .9, .01), liscio(tinta("#e4eef2"), .06, 1., .01)
    sagomato([verso_su([(-1.47, .140), (-1.30, .100), (-1.12, .035), (-1.12, .245), (-1.30, .180)])], .070, metallo("ottone", .12), .030, .018)
    a = [(-1.14, -.030), (.86, -.030), (.86, .310), (-1.14, .310)]
    z = pannello(a, tr, .120, .012, smusso=.030)
    for y in (.065, .215):
        sagomato([rett(1.98, .010, .002)], .002, liscio(tinta("#a9bcc6"), .2, .8, 0), z, .0004, -.140, y)
    tp = raccorda([(.66, -.090), (1.36, -.070), (1.44, .0), (1.44, .28), (1.36, .350), (.66, .370), (.66, -.090)], .05)[:-1]
    sagomato([verso_su(tp)], .160, bl, .012, .050)
    sagomato([rett(.640, .070, .03)], .030, bl, .172, .010, .880, .300)
    for x, y in ((1.34, .10), (1.38, .20), (1.28, .18), (1.36, .02)):
        sagomato([ovale(.026, .016, 20)], .002, liscio(tinta("#10265f"), .5, .4, 0), .172, .0005, x, y, 30)
    piatta("La Biro Blu", LILITA, -.230, .140, z + .003, 1.56, .250, pittura("blu", .02))
    sul_muro("cartoleria · scuola", JOSEFINO, .0, -.220, 1.90, .190, pittura("carminio", .05), peso=700)
    tubo([(-1.40 + .100 * k, -.420 + .030 * (1 if k % 2 else -1), .014) for k in range(29)], .009, liscio(tinta("#1c3f9a"), .5, .4, 0))


@insegna("nardo_scavoloni")
def f():
    """Cucine: lo scavo archeologico, e sotto due metri di terra rossa è uscita una cucina componibile. Del Neolitico, ma con la lavastoviglie."""
    strada((3.2, 1.6))
    te = granuloso((.46, .20, .10), (.32, .13, .06), 12, .018, .95)
    z = pannello(rotta(2.92, 1.50, .016, .06, 5), te, .050, .012, smusso=.016)
    sagomato([rett(2.94, .110, .02)], .070, granuloso((.24, .42, .12), (.15, .28, .07), 40, .016, .95), .012, .016, 0, .690)
    b = verso_su(curva([(.10, .50), (.60, .54), (1.20, .50), (1.38, .20), (1.34, -.40), (1.10, -.64), (.40, -.62), (.10, -.50), (.04, .0)], True, 8))
    zb = pannello(b, granuloso((.30, .12, .06), (.20, .08, .04), 12, .012, .95), .004, z, smusso=.001)
    bi = liscio(tinta("#f1ece0"), .2, .8, .12)
    zc = pannello(rett(1.04, .900, .02), bi, .090, zb - .02, x=.720, y=-.060, gradi=-7, smusso=.016)
    def su(x, y):
        t = math.radians(-7)
        return .720 + x * math.cos(t) - y * math.sin(t), -.060 + x * math.sin(t) + y * math.cos(t)
    ac = metallo("alluminio", .2)
    x, y = su(0, .400)
    sagomato([rett(1.14, .080, .01)], .050, ac, zc - .02, .010, x, y, -7)
    for s in (-.34, -.12, .12, .34):
        x, y = su(s, .290)
        borchia(x, y, zc - .002, .038, liscio((.08, .08, .09), .3, .6, 0))
    x, y = su(-.020, -.110)
    sagomato([rett(.840, .540, .04)], .016, liscio((.05, .055, .06), .08, .95, .03), zc - .002, .006, x, y, -7)
    x, y = su(-.020, .175)
    sagomato([rett(.760, .034, .015)], .030, ac, zc, .010, x, y, -7)
    for k in range(3):
        x, y = su(-.020, -.02 - .12 * k)
        sagomato([rett(.720, .012, .002)], .002, liscio(tinta("#7f868a"), .3, .6, 0), zc + .014, .0005, x, y, -7)
    for p in ([(.42, -.44), (.60, -.60), (.20, -.66), (.02, -.42), (.16, -.30)], [(1.34, -.20), (1.42, -.56), (1.10, -.70), (1.06, -.52), (1.20, -.40)]):
        sagomato([verso_su(curva(p, True, 6))], .120, te, z - .01, .040)
    piatta("SCAVOLONI", STAAT, -.700, .330, z + .002, 1.36, .300, pittura("crema", .06))
    piatta("cucine · mobili", JOSEFINO, -.700, .030, z + .002, 1.24, .180, pittura("giallo", .05), peso=700)
    sagomato([verso_su(raccorda([(-1.30, -.56), (-.92, -.30), (-.78, -.44), (-1.30, -.56)], .02)[:-1])], .020, ac, z + .030, .006)
    tubo([(-.85, -.37, z + .040), (-.72, -.30, z + .050), (-.66, -.34, z + .050)], .014, ac)
    tubo([(-.66, -.34, z + .050), (-.34, -.18, z + .050)], .040, vero("oak_veneer_01", .3), morbido=False)


@insegna("nardo_non_ti_fidare")
def f():
    """Parrucchiere: il taglio a scodella, con la scodella. «Una spuntatina», aveva detto. Non ti fidare."""
    strada((3.2, 1.6))
    bi = liscio(tinta("#f6f1e4"), .10, .92, .02)
    a = curva([(-1.36, -.10), (-1.28, .24), (-.96, .56), (-.44, .70), (.44, .70), (.96, .56), (1.28, .24), (1.36, -.10)], False, 9)
    z = pannello(verso_su(a), bi, .150, .040, smusso=.060)
    sagomato([rett(.700, .070, .02)], .120, bi, .030, .030, 0, .720)
    sagomato([rett(2.86, .090, .045)], .190, bi, .026, .030, 0, -.120)
    ritaglia([[(x, y + .015) for x, y in rett(2.9, .044, .002)]], a, pittura("blu", .03), z, .0006, -.030)
    ca = [liscio(tinta(c), .3, .7, .02) for c in ("#3a2115", "#54301c", "#2c180e")]
    for k in range(57):
        x = -1.290 + .0461 * k
        tubo([(x, -.10, .060 + .012 * (k % 3)), (x * 1.01, -.36, .070 + .012 * (k % 3)), (x * 1.0, -.545, .060 + .010 * (k % 3))], .028, ca[k % 3], morbido=False)
    piatta("Non Ti Fidare", LOBSTER, 0, .300, z + .002, 1.90, .400, pittura("carminio", .03))
    sul_muro("taglio · piega", JOSEFINO, 0, -.680, 1.40, .170, pittura("bosco", .05), peso=700)


@insegna("nardo_mini_store")
def f():
    """Abbigliamento: la minigonna a pieghe scozzese, che occupa mezza via. È mini solo addosso a chi la compra."""
    strada((3.2, 1.3))
    a = [(-.98, .48), (.98, .48), (1.46, -.56), (-1.46, -.56)]
    ro = stoffa("carminio", .05, .03)
    for k in range(12):
        x0, x1 = -.98 + 1.96 * k / 12, -.98 + 1.96 * (k + 1) / 12
        b0, b1 = -1.46 + 2.92 * k / 12, -1.46 + 2.92 * (k + 1) / 12
        p = [(x0, .44), (x1 + .02, .44), (b1 + .03 if k < 11 else b1, -.56), (b0, -.56 - .020)]
        zp = pannello(verso_su(p), ro, .040, .012 + .003 * (k % 3), smusso=.010)
        for c, t, l in (("blu", .30, .060), ("giallo", .62, .016)):
            q = [(x0 + (x1 - x0) * t, .44), (x0 + (x1 - x0) * t + l * .7, .44), (b0 + (b1 - b0) * t + l, -.56), (b0 + (b1 - b0) * t, -.56)]
            sagomato([verso_su(q)], .0012, pittura(c, .08), zp, .0003)
        for c, y, h in (("blu", -.380, .060), ("giallo", -.470, .016)):
            t = (.44 - y) / 1.0
            q = [(x0 + (b0 - x0) * t + .01, y - h / 2), (x1 + (b1 - x1) * t - .01, y - h / 2), (x1 + (b1 - x1) * t - .01, y + h / 2), (x0 + (b0 - x0) * t + .01, y + h / 2)]
            sagomato([verso_su(q)], .0012, pittura(c, .08), zp + .0016, .0003)
    sagomato([rett(2.02, .130, .02)], .080, liscio(tinta("#6e1620"), .7, .2, .03), .012, .014, 0, .500)
    borchia(.90, .500, .092, .040, metallo("ottone", .12))
    zt = pannello(rett(1.84, .510, .06), liscio(col("crema"), .8, .2, .03), .010, .060, y=.090, smusso=.003)
    piatta("MINI STORE", LILITA, 0, .165, zt + .001, 1.62, .270, pittura("notte", .03))
    piatta("abiti · maglie · jeans", JOSEFINO, 0, -.075, zt + .001, 1.50, .130, pittura("carminio", .03), peso=700)


@insegna("nardo_don_cirillo_e_peppino")
def f():
    """Paninoteca: il panino col cappello da prete e quello col berretto rosso. Litigano da sessant'anni, sempre allo stesso tavolo."""
    strada((3.2, 1.6))
    pa = [granuloso((.84, .52, .20), (.64, .35, .10), 20, .008, .5), liscio(tinta("#5c2f1a"), .8, .2, .03)]
    for s, n in ((-1, "Don Cirillo"), (1, "Peppino")):
        cx = s * .740
        sagomato([verso_su(raccorda([(cx - .66, -.62), (cx + .66, -.62), (cx + .69, -.42), (cx - .69, -.42), (cx - .66, -.62)], .07)[:-1])], .130, pa[0], .012, .045)
        sagomato([rett(1.40, .120, .05)], .140, pa[1], .016, .030, cx, -.375)
        sagomato([verso_su([(cx - .71, -.32), (cx + .71, -.32), (cx + .50, -.37), (cx + .36, -.43), (cx + .18, -.35), (cx - .30, -.35), (cx - .44, -.42), (cx - .58, -.35)])], .012, liscio(col("giallo"), .3, .6, .01), .150, .003)
        sagomato([verso_su(curva([(cx - .72 + .072 * k, -.285 + (.022 if k % 2 else -.022)) for k in range(21)] , False, 4) + [(cx + .72, -.22), (cx - .72, -.22)])], .130, liscio(tinta("#5f9a3a"), .4, .5, .01), .018, .010)
        a = curva([(cx - .71, -.24), (cx - .69, .0), (cx - .46, .20), (cx, .27), (cx + .46, .20), (cx + .69, .0), (cx + .71, -.24)], False, 9)
        z = pannello(verso_su(a), pa[0], .150, .020, smusso=.060)
        piatta(n, LOBSTER, cx, -.020, z + .002, 1.12, .270 if s < 0 else .300, pittura("bordeaux", .02))
    ne = liscio((.045, .042, .05), .75, .25, .03)
    sagomato([ovale(.600, .085, 70)], .190, ne, .014, .030, -.740, .280)
    sagomato([verso_su(curva([(-1.02, .29), (-1.00, .50), (-.86, .60), (-.62, .60), (-.48, .50), (-.46, .29)], False, 8))], .160, ne, .016, .060)
    sagomato([rett(.550, .050, .01)], .172, liscio((.16, .14, .17), .4, .5, 0), .016, .006, -.740, .345)
    rs = liscio(col("carminio"), .75, .25, .03)
    sagomato([verso_su(curva([(.34, .26), (.34, .50), (.56, .66), (.96, .68), (1.28, .52), (1.24, .28)], False, 8))], .160, rs, .016, .070)
    sagomato([verso_su(curva([(.20, .22), (.34, .33), (.70, .34), (.72, .25), (.44, .23)], True, 7))], .200, rs, .014, .030)
    piatta("hamburger", JOSEFINO, -.740, -.525, .145, .90, .135, pittura("bordeaux", .02), peso=700)
    piatta("panini", JOSEFINO, .740, -.525, .145, .70, .135, pittura("bordeaux", .02), peso=700)
    sul_muro("e", LOBSTER, 0, .360, .26, .260, pittura("bordeaux", .05))


@insegna("nardo_menome")
def f():
    """Ristorante: la bolla sul tovagliolo di carta: «Me?», «No, me!». Il conto se lo passano da un'ora, e il nome è rimasto."""
    strada((3.2, 1.6))
    def bolla(w, h, x, y, s):
        p = [(x + w / 2 * math.cos(t), y + h / 2 * math.sin(t)) for t in [2 * math.pi * k / 90 for k in range(90)]]
        c = [(x + s * w * .16, y - h * .40), (x + s * w * .36, y - h * .34), (x + s * w * .40, y - h * .66)]
        return fusa(p, verso_su(c))
    n = liscio((.05, .05, .07), .5, .4, .02)
    for w, h, x, y, s, c, t, tc, l, a in ((1.52, .94, -.700, .250, -1, "crema", "ME", "blu", .86, .440), (1.66, .96, .630, -.130, 1, "giallo", "NO, MÈ", "carminio", 1.26, .400)):
        b = bolla(w, h, x, y, s)
        d = .03 if s > 0 else 0
        sagomato([largo_(b, .030)], .040 + d, n, .012, .006)
        z = pannello(b, liscio(col(c), .4, .5, .03), .008, .051 + d, smusso=.002)
        piatta(t, BANGERS, x, y + .010, z + .001, l, a, pittura(tc, .03))
    sul_muro("ciceri e tria", JOSEFINO, -.800, -.480, 1.20, .200, pittura("bosco", .05), peso=700)
    sul_muro("orecchiette", JOSEFINO, -.440, -.700, 1.10, .180, pittura("bosco", .05), peso=700)


@insegna("nardo_di_annetta")
def f():
    """Panificio: il fazzoletto a pallini con cui Annetta si lega i capelli prima d'impastare. Se lo leva solo a Ferragosto."""
    strada((3.2, 1.5))
    bl = stoffa("petrolio", .05, .03)
    a = verso_su(curva([(-1.16, .22), (-.90, .52), (-.30, .66), (.30, .66), (.90, .52), (1.16, .22), (.80, -.10), (.38, -.46), (0, -.68), (-.38, -.46), (-.80, -.10)], True, 7))
    z = pannello(a, bl, .060, .012, smusso=.026)
    for s in (-1, 1):
        sagomato([goccia(s * 1.02, .20, .48, .240, 20 if s > 0 else 160)], .050, bl, .030, .018)
        sagomato([goccia(s * 1.02, .18, .46, .200, -38 if s > 0 else 218)], .050, bl, .024, .018)
        sagomato([ovale(.090, .110, 30)], .090, bl, .030, .034, s * 1.06, .200)
    r = [[(x + .046 * math.cos(t), y + .046 * math.sin(t)) for t in [2 * math.pi * k / 20 for k in range(20)]] for j in range(9) for x, y in [(-1.1 + .22 * k + .11 * (j % 2), .58 - .155 * j) for k in range(11)] if not (abs(x) < .88 and -.18 < y < .46)]
    ritaglia(r, a, pittura("crema", .05), z, .0008, -.030)
    piatta("Di Annetta", LOBSTER, 0, .240, z + .002, 1.56, .360, pittura("crema", .03))
    piatta("puccia · pizzi · friselle", JOSEFINO, 0, -.060, z + .002, 1.24, .125, pittura("giallo", .03), peso=700)


@insegna("nardo_fueghino")
def f():
    """Pizzeria: l'estintore coricato accanto al forno. Fueghino, da piccolo, aveva cominciato con le tende di mamma."""
    strada((3.2, 1.4))
    ro, ne = liscio(col("carminio"), .12, .9, .03), liscio((.05, .05, .055), .5, .4, .03)
    a = raccorda([(-1.20, -.46), (.72, -.46), (.98, -.18), (.98, .18), (.72, .46), (-1.20, .46), (-1.20, -.46)], .16)[:-1]
    a = [(x, y + .04) for x, y in verso_su(a)]
    z = pannello(a, ro, .190, .012, smusso=.080)
    sagomato([rett(.120, .840, .03)], .170, ne, .012, .024, -1.220, .040)
    sagomato([rett(.160, .300, .03)], .150, metallo("ottone", .15), .020, .026, 1.040, .040)
    sagomato([verso_su(raccorda([(1.10, .10), (1.10, -.04), (1.44, -.16), (1.47, -.06), (1.10, .10)], .02)[:-1])], .060, ne, .040, .014)
    sagomato([verso_su(raccorda([(1.10, .06), (1.10, .18), (1.44, .36), (1.47, .28), (1.10, .06)], .02)[:-1])], .060, ne, .060, .014)
    tubo([(1.02, -.10, .080), (1.10, -.40, .070), (.80, -.57, .060), (.10, -.585, .050), (-.66, -.565, .050)], .030, ne)
    sagomato([verso_su([(-.64, -.52), (-.64, -.61), (-1.02, -.655), (-1.02, -.475)])], .060, ne, .020, .014)
    borchia(1.04, .22, .120, .062, liscio(col("bianco"), .2, .8, 0))
    zt = pannello(rett(1.72, .600, .05), liscio(col("crema"), .4, .5, .03), .006, z, x=-.120, y=.040, smusso=.002)
    piatta("FUEGHINO", ANTON, -.120, .130, zt + .001, 1.44, .320, pittura("carminio", .03))
    piatta("pizze · calzoni", JOSEFINO, -.120, -.150, zt + .001, 1.20, .150, pittura("nero", .03), peso=700)


@insegna("nardo_calcagno")
def f():
    """Supermercato: la busta della spesa con le scarpe da ginnastica, che se l'è data a gambe. Era piena: la fila era lunga."""
    strada((3.2, 1.6))
    ve = liscio(tinta("#0e5a64"), .35, .6, .03)
    a = raccorda([(-1.26, .54), (1.34, .54), (1.20, -.34), (-1.14, -.34), (-1.26, .54)], .06)[:-1]
    z = pannello(verso_su(a), ve, .110, .030, smusso=.030)
    tubo([(-.44, .52, .060), (-.36, .70, .060), (.0, .745, .060), (.36, .70, .060), (.44, .52, .060)], .028, liscio(col("crema"), .6, .3, .02))
    pelle, bi = liscio(tinta("#0e5a64"), .5, .4, .02), liscio(col("bianco"), .4, .5, .04)
    for x0, x1, y1, g in ((-.46, -.86, -.56, -24), (.40, .74, -.60, 8)):
        tubo([(x0, -.30, .060), ((x0 + x1) / 2 + (.10 if x0 < 0 else .06), -.46, .060), (x1, y1, .060)], .045, pelle)
        p = raccorda([(-.17, .09), (-.02, .09), (.06, .02), (.24, -.02), (.28, -.10), (-.18, -.10), (-.17, .09)], .03)[:-1]
        sagomato([verso_su(spostata(p, x1, y1 - .01, g))], .120, liscio(col("carminio"), .5, .4, .03), .020, .034)
        sagomato([spostata(rett(.480, .045, .02), x1 + .05 + .10 * math.sin(math.radians(g)), y1 - .01 - .105 * math.cos(math.radians(g)) + .05 * math.sin(math.radians(g)), g)], .130, bi, .020, .010)
    for k in range(3):
        y = .36 - .26 * k
        tubo([(-1.46, y, .020), (-1.30 + .03 * k, y, .020)], .016, liscio(col("nero"), .6, .3, 0), morbido=False)
    piatta("CALCAGNO", PAYTONE, .030, .210, z + .002, 2.00, .320, pittura("giallo", .03))
    piatta("spesa di tutti i giorni", JOSEFINO, .030, -.120, z + .002, 1.84, .160, pittura("crema", .03), peso=700)


@insegna("nardo_lachi")
def f():
    """Caffetteria: il quadrifoglio di quattro tazzine viste dall'alto, coi manici in dentro. Porta fortuna, e pure la sveglia."""
    strada((3.2, 1.0))
    cx, cy = -.960, .0
    ve = [liscio(tinta(c), .12, .9, .01) for c in ("#3f8f45", "#2f7a3a")]
    for k in range(4):
        t = math.radians(45 + 90 * k)
        x, y = cx + .235 * math.cos(t), cy + .235 * math.sin(t)
        sagomato([cerchio(.222, 60)], .030, ve[k % 2], .012 + .004 * (k % 2), .012, x, y)
        sagomato([cerchio(.160, 50)], .060, liscio(col("bianco"), .1, .9, .01), .040, .016, x, y)
        sagomato([cerchio(.132, 50)], .004, liscio(tinta("#3a1d0e"), .06, .98, 0), .099, .001, x, y)
        sagomato([cerchio(.132, 50), cerchio(.112, 50)[::-1]], .002, liscio(tinta("#b67a3c"), .2, .7, 0), .1035, .0004, x, y)
    tubo([(cx, cy, .030), (cx + .10, -.30, .026), (cx + .30, -.43, .026)], .026, ve[1])
    scritta("Lachi", LILITA, .560, .140, .012, 1.50, .460, liscio(col("bosco"), .2, .7, .04), d=.042, smusso=.007)
    sul_muro("colazioni · merende", JOSEFINO, .560, -.290, 1.70, .200, pittura("bordeaux", .05), peso=700)


@insegna("nardo_svapo_store")
def f():
    """Tabacchi: la teiera che fischia. È stata la prima a svapare, e nessuno le ha mai detto di andare fuori."""
    strada((3.2, 1.6))
    sm = liscio(tinta("#2b2f6b"), .08, .95, .03)
    a = verso_su(curva([(-.96, -.64), (-1.10, -.20), (-.88, .18), (-.40, .34), (.30, .34), (.78, .18), (1.00, -.20), (.86, -.64), (0, -.70)], True, 9))
    z = pannello(a, sm, .170, .012, smusso=.070)
    sagomato([verso_su(raccorda([(.84, -.28), (1.22, .20), (1.40, .20), (1.16, -.34), (.90, -.56), (.84, -.28)], .05)[:-1])], .110, sm, .020, .040)
    sagomato([rett(.250, .050, .02)], .120, metallo("alluminio", .12), .018, .014, 1.310, .215)
    sagomato([ovale(.400, .075, 50)], .130, sm, .018, .040, -.050, .345)
    borchia(-.05, .430, .070, .062, liscio((.05, .05, .05), .3, .7, 0))
    tubo([(-.84, .20, .060), (-.80, .54, .060), (-.40, .70, .060), (.30, .70, .060), (.70, .54, .060), (.74, .20, .060)], .034, liscio((.05, .05, .05), .4, .6, 0))
    va = liscio(tinta("#f7f7f4"), .9, .1, 0)
    for x, y, q in ((1.28, .36, .075), (1.36, .48, .095), (1.26, .60, .110), (1.06, .67, .090)):
        sagomato([cerchio(q, 40)], .040, va, .012 + .006 * q * 10, .018, x, y)
    piatta("SVAPO", RIGHTEOUS, -.060, .070, z + .002, 1.24, .290, pittura("crema", .03))
    piatta("STORE", RIGHTEOUS, -.060, -.240, z + .002, 1.00, .230, pittura("giallo", .03))
    piatta("tabacchi · giochi · ricariche", JOSEFINO, -.050, -.490, z + .002, 1.40, .110, pittura("crema", .03), peso=700)


@insegna("nardo_confusion")
def f():
    """Parrucchiere: il cubo coi quadratini colorati, e una lettera per casella. La riga di mezzo è rimasta a metà giro, come la permanente."""
    strada((3.2, 1.6))
    ne = liscio((.045, .045, .05), .25, .7, .02)
    C = ["carminio", "giallo", "blu", "verde", "arancio", "bianco", "giallo", "verde", "carminio"]
    for r in range(3):
        y = .490 - .490 * r
        dx = .170 if r == 1 else 0
        sagomato([rett(1.54, .480, .05)], .140, ne, .012, .020, -.640 + dx, y)
        for k in range(3):
            j = 3 * r + k
            x = -.640 + dx + .500 * (k - 1)
            z = pannello(rett(.440, .410, .06), liscio(col(C[j]), .2, .8, .02), .008, .150, x=x, y=y, smusso=.004)
            piatta("CONFUSION"[j], LILITA, x, y, z + .001, .36, .300, pittura("nero" if C[j] in ("giallo", "bianco", "arancio") else "crema", .02))
    sul_muro("taglio", JOSEFINO, .900, .170, .94, .270, pittura("bordeaux", .05), peso=700)
    sul_muro("piega", JOSEFINO, .960, -.190, .84, .270, pittura("bordeaux", .05), peso=700)


@insegna("nardo_uniaureo")
def f():
    """Supermercato: la sezione aurea, quella delle conchiglie e dei templi greci, applicata allo scaffale dei pelati."""
    strada((3.2, 1.6))
    f_ = 1.618
    h = 1.50
    w = h * f_
    z = pannello(rett(w, h, .01), liscio(col("crema"), .7, .3, .04), .040, .012, smusso=.008)
    oro = liscio(tinta("#b07a18"), .2, .8, .01)
    x0, y0, x1, y1 = -w / 2, -h / 2, w / 2, h / 2
    q = []
    K = ("petrolio", "giallo", "carminio", "verde", "arancio", "viola", "blu")
    for k in range(7):
        s = min(x1 - x0, y1 - y0)
        if k % 4 == 0:
            r, c, g0 = (x0, y0, x0 + s, y1), (x0 + s, y0), 180
            x0 += s
        elif k % 4 == 1:
            r, c, g0 = (x0, y1 - s, x1, y1), (x0, y1 - s), 90
            y1 -= s
        elif k % 4 == 2:
            r, c, g0 = (x1 - s, y0, x1, y1), (x1 - s, y1), 0
            x1 -= s
        else:
            r, c, g0 = (x0, y0, x1, y0 + s), (x1, y0 + s), 270
            y0 += s
        sagomato([rett(r[2] - r[0] - .016, r[3] - r[1] - .016, .004)], .0015, pittura(K[k], .06) if k else pittura("notte", .06), z, .0004, (r[0] + r[2]) / 2, (r[1] + r[3]) / 2)
        arco = [(c[0] + s * math.cos(math.radians(g0 - 9 * j)), c[1] + s * math.sin(math.radians(g0 - 9 * j))) for j in range(11)]
        q += arco if not q else arco[1:]
    tubo([(x, y, z + .010) for x, y in q], .014, metallo("oro", .08), morbido=False)
    X = -w / 2 + .75
    piatta("UNI", RIGHTEOUS, X + .100, .080, z + .003, .86, .330, pittura("giallo", .03))
    piatta("AUREO", RIGHTEOUS, X + .060, -.290, z + .003, 1.20, .330, pittura("crema", .03))
    piatta("spesa di", JOSEFINO, .640, .400, z + .003, .46, .130, pittura("nero", .03), peso=700)
    piatta("tutti i giorni", JOSEFINO, .690, .230, z + .003, .66, .120, pittura("nero", .03), peso=700)


costruisci_tutte()
