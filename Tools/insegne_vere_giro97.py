"""Le insegne di Lecce, prima parte (novantasettesimo giro, gennaio 2027): il nome sta sull'oggetto, mai la targa col pupazzetto a lato.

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


@insegna("lecce_mezzo_quindo")
def f():
    """Rosticceria: il muro delle frazioni, quello della maestra. Mezzo quinto fa un decimo, e con un decimo di rustico non si sazia nessuno."""
    strada((3.2, 1.6))
    z = pannello(rett(2.94, 1.52, .03), vero("oak_veneer_01", .6, luce=.9), .040, .012, smusso=.008)
    zz = pannello(rett(2.78, .560, .015), liscio(col("carminio"), .35, .6, .02), .050, z, x=0, y=.400, smusso=.014)
    piatta("MEZZO QUINTO", LILITA, 0, .400, zz + .001, 2.46, .340, pittura("crema", .02))
    for k in range(5):
        x = -1.112 + .556 * k
        zq = pannello(rett(.546, .300, .012), liscio(col(("giallo", "arancio")[k % 2]), .35, .6, .02), .050, z, x=x, y=-.060, smusso=.012)
        piatta("1/5", OVERPASS, x, -.060, zq + .001, .36, .170, pittura("marrone", .02), peso=800)
    for k in range(9):
        x = -1.251 + .278 * k
        zq = pannello(rett(.268, .190, .010), liscio(col(("verde", "petrolio")[k % 2]), .35, .6, .02), .050, z, x=x, y=-.330, smusso=.010)
        piatta("1/10", OVERPASS, x, -.330, zq + .001, .20, .085, pittura("crema", .02), peso=800)
    zq = pannello(rett(.268, .190, .010), metallo("oro", .1), .050, z + .030, x=1.290, y=-.300, gradi=-14, smusso=.010)
    piatta("1/10", OVERPASS, 1.290, -.300, zq + .001, .20, .085, pittura("bordeaux", .02), peso=800, gradi=-14)
    piatta("pizze · rustici · panzerotti", JOSEFINO, 0, -.590, z + .001, 2.20, .170, pittura("bordeaux", .02), peso=700)


@insegna("lecce_della_luba")
def f():
    """Caffè: il cartone del latte della lupa. Intero, di giornata: due gemelli l'hanno provato e si sono messi a fondare città."""
    strada((3.2, 1.4))
    bi = liscio(tinta("#f4f1e8"), .35, .6, .02)
    z = pannello(rett(2.06, 1.24, .02), bi, .120, .012, x=-.420, smusso=.012)
    sagomato([verso_su([(.60, -.62), (1.16, -.40), (1.16, .40), (.60, .62)])], .090, liscio(tinta("#dedacd"), .35, .6, .02), .014, .010)
    sagomato([rett(.270, .820, .012)], .050, bi, .030, .008, 1.300, 0)
    for k in range(9):
        sagomato([rett(.200, .012, .004)], .004, liscio(tinta("#b9b4a5"), .6, .2, 0), .079, .001, 1.300, -.340 + .085 * k)
    bl = pittura("petrolio", .03)
    sagomato([rett(2.00, .300, .004)], .001, bl, z, .0002, -.420, -.460)
    sagomato([rett(2.00, .050, .004)], .001, pittura("carminio", .03), z, .0002, -.420, .540)
    # la lupa che ulula, di profilo, sul tondo della luna
    lx, ly = -1.050, .130
    sagomato([cerchio(.330, 60)], .002, liscio(tinta("#f3d77a"), .5, .4, 0), z, .0005, lx, ly)
    lu = [(-.27, -.27), (-.31, -.16), (-.25, -.12), (-.20, .0), (-.12, .09), (-.15, .15), (-.20, .19), (-.10, .20), (-.13, .25), (-.03, .22), (.05, .27), (.11, .31), (.135, .295), (.11, .24), (.145, .25), (.15, .23), (.07, .14), (.05, .05), (.08, -.06), (.07, -.24), (.13, -.25), (.13, -.27), (-.02, -.27), (-.03, -.16), (-.07, -.27)]
    sagomato([verso_su([(lx + x, ly + y) for x, y in lu])], .004, liscio(tinta("#4a4f58"), .6, .3, .02), z + .002, .001)
    piatta("DELLA LUPA", ALFA, -.060, .210, z + .001, 1.26, .300, pittura("petrolio", .02))
    piatta("intero · di giornata", JOSEFINO, -.060, -.070, z + .001, 1.10, .125, pittura("carminio", .02), peso=700)
    piatta("caffè · cornetti · pasticciotti", JOSEFINO, -.420, -.460, z + .002, 1.84, .150, pittura("crema", .02), peso=700)


@insegna("lecce_vesubio")
def f():
    """Ristorante: il Vesuvio di spaghetti, in eruzione di sugo. L'evacuazione comincia quando finisce il pane."""
    strada((3.2, 1.6))
    r = random.Random(5)
    pa = [liscio(tinta(c), .35, .6, .01) for c in ("#f2cf7a", "#e8bd5e", "#f7dc96")]
    L = lambda y: .30 + (1.10 - .30) * ((.36 - y) / 1.02) ** .85 if y < .36 else .30
    a = [(-1.14, -.66), (-.74, -.24), (-.44, .08), (-.28, .36), (.28, .36), (.44, .08), (.74, -.24), (1.14, -.66)]
    sagomato([verso_su(a)], .050, pa[1], .020, .010)
    for k in range(40):
        y = -.62 + .96 * (k / 39)
        q = L(y)
        p = [(x, y + .035 * math.sin(6 * x + k * 1.7), .075 + .012 * math.sin(9 * x + k)) for x in [-q + 2 * q * j / 12 for j in range(13)]]
        tubo(p, .020, pa[k % 3])
    su = liscio(tinta("#c0271a"), .12, .9, .02)
    c_ = curva([(-.30, .36), (-.34, .44), (0, .48), (.34, .44), (.30, .36), (.32, .14), (.24, -.02), (.16, .16), (.08, -.10), (.0, -.22), (-.09, .06), (-.20, .16), (-.30, -.06), (-.36, .10)], True, 6)
    sagomato([verso_su(c_)], .050, su, .088, .020)
    for x, y, q in ((-.16, .62, .060), (.18, .66, .050), (.02, .56, .048), (-.36, .58, .040), (.40, .56, .042), (.06, .72, .034)):
        borchia(x, y, .050, q, su)
    for x, y, g in ((-.12, .40, 30), (.14, .38, 150)):
        sagomato([goccia(x, y, .20, .110, g)], .012, liscio(col("verde"), .4, .5, 0), .140, .003)
    sagomato([ovale(1.420, .085, 90)], .060, liscio(col("bianco"), .1, .9, .02), .012, .024, 0, -.690)
    zt = pannello(rett(1.78, .380, .18), liscio(col("bordeaux"), .3, .6, .02), .030, .110, y=-.420, smusso=.010)
    piatta("VESUVIO", CINZEL, 0, -.410, zt + .001, 1.46, .260, pittura("crema", .02), peso=900)
    sul_muro("cucina", JOSEFINO, -1.080, .170, .70, .190, pittura("bordeaux", .05), peso=700)
    sul_muro("salentina", JOSEFINO, 1.020, .170, .86, .190, pittura("bordeaux", .05), peso=700)


@insegna("lecce_joyca")
def f():
    """Ristorante: il comando della console, con le portate al posto dei pulsanti. Si vince a chi finisce il dolce per primo."""
    strada((3.2, 1.6))
    a = curva([(-1.30, -.60), (-1.46, -.30), (-1.34, .26), (-1.06, .48), (-.50, .46), (0, .42), (.50, .46), (1.06, .48), (1.34, .26), (1.46, -.30), (1.30, -.60), (1.02, -.56), (.74, -.24), (0, -.24), (-.74, -.24), (-1.02, -.56)], True, 8)
    z = pannello(verso_su(a), liscio(tinta("#e9e6df"), .35, .6, .02), .130, .016, smusso=.045)
    for s in (-1, 1):
        sagomato([rett(.440, .090, .04)], .070, liscio(col("ardesia"), .35, .6, .02), .012, .020, s * .880, .520)
    pannello(rett(.120, .400, .03), liscio(col("ardesia"), .35, .6, .02), .030, z - .002, x=-1.000, y=.080, smusso=.012)
    pannello(rett(.400, .120, .03), liscio(col("ardesia"), .35, .6, .02), .0302, z - .002, x=-1.000, y=.080, smusso=.012)
    # le portate: pomodoro, oliva, polpetta, uovo
    cx, cy = 1.000, .080
    for dx, dy, c in ((0, .150, "carminio"), (.150, 0, "verde"), (0, -.150, "marrone"), (-.150, 0, "bianco")):
        sagomato([cerchio(.084, 40)], .045, liscio(col(c), .15, .8, .02) if c != "marrone" else granuloso((.42, .22, .10), (.24, .11, .05), 20, .012, .8), z - .002, .030, cx + dx, cy + dy)
        if c == "bianco":
            borchia(cx + dx, cy + dy, z + .040, .040, liscio(col("giallo"), .1, .9, 0))
        if c == "carminio":
            for g in range(5):
                sagomato([goccia(cx + dx, cy + dy, .055, .024, 72 * g + 18)], .004, liscio(col("bosco"), .5, .4, 0), z + .042, .001)
        if c == "verde":
            sagomato([cerchio(.026, 20)], .006, liscio(col("carminio"), .2, .7, 0), z + .042, .002, cx + dx, cy + dy)
    zs = pannello(rett(1.300, .440, .05), liscio(tinta("#1b2f5b"), .15, .9, .02), .012, z - .002, y=.100, smusso=.005)
    piatta("JOYCA", BUNGEE, 0, .100, zs + .001, 1.12, .290, pittura("giallo", .02))
    tubo([(0, .44, .08), (.05, .58, .06), (-.10, .66, .05), (-.02, .78, .04)], .022, liscio(col("ardesia"), .5, .4, .02))
    sul_muro("cucina salentina", JOSEFINO, 0, -.540, 1.60, .210, pittura("bordeaux", .05), peso=700)


@insegna("lecce_argentato")
def f():
    """Caffè: le mollette d'argento per la zolletta, quelle del servizio buono. Si usano a Natale e quando viene il notaio."""
    strada((3.2, 1.5))
    ag = metallo("cromo", .10, .05, .1)
    for s in (-1, 1):
        a = [(-1.44, 0), (-1.38, .20), (-1.10, .34), (.40, .30), (.84, .22)]
        b = [(.84, .10), (.40, .155), (-1.08, .175), (-1.24, .11), (-1.30, 0)]
        p = curva(a, False, 8) + curva(b, False, 8)
        sagomato([verso_su([(x, s * y) for x, y in p])], .060, ag, .030 + .004 * s, .016)
        q = [(.80, .22), (.92, .24), (1.02, .19), (.94, .165), (1.03, .115), (.93, .11), (.80, .10)]
        sagomato([verso_su([(x, s * y) for x, y in q])], .070, ag, .026, .016)
        for k in range(8):
            borchia(-.94 + .17 * k, s * .245, .090 + .004 * s, .020, ag)
    zu = granuloso((.97, .96, .93), (.84, .83, .80), 30, .008, .7)
    pannello(rett(.340, .340, .02), zu, .200, .020, x=1.180, y=0, gradi=8, smusso=.016)
    piatta("ARGENTATO", CINZEL, -.170, 0, .003, 1.94, .245, pittura("bordeaux", .03), peso=900)
    for x, y, q in ((.66, .44, .10), (-1.30, .46, .08), (1.34, .36, .07)):
        sagomato([[(x + (q if k % 2 == 0 else q * .2) * math.cos(math.pi * k / 4), y + (q if k % 2 == 0 else q * .2) * math.sin(math.pi * k / 4)) for k in range(8)]], .010, liscio(col("bianco"), .3, .6, 0), .012, .002)
    sul_muro("caffè · cornetti · pasticciotti", JOSEFINO, 0, -.560, 2.50, .200, pittura("bosco", .05), peso=700)


@insegna("lecce_milo")
def f():
    """Ristorante: il cavaliere «riservato» sul tavolo buono. Milò prenotato. E tu chi sei? Il cugino. Di chi? Di tutti."""
    strada((3.2, 1.6))
    to = stoffa(tinta("#f6f1e6"), .5, .03)
    sagomato([verso_su([(-1.46, -.72), (1.46, -.72), (1.46, -.46), (-1.46, -.46)])], .050, to, .012, .014)
    for k in range(18):
        sagomato([rett(.080, .080, .002)], .001, pittura("carminio", .05), .0622, .0002, -1.36 + .160 * k, -.520)
        sagomato([rett(.080, .080, .002)], .001, pittura("carminio", .05), .0622, .0002, -1.28 + .160 * k, -.600) if k < 17 else None
    sagomato([verso_su([(-1.06, -.44), (1.30, -.44), (1.14, .72), (-.90, .72)])], .020, liscio(tinta("#b8b1a0"), .7, .2, .02), .014, .004)
    z = pannello(verso_su([(-1.20, -.48), (1.20, -.48), (1.04, .70), (-1.04, .70)]), liscio(tinta("#fbf7ec"), .6, .3, .02), .030, .050, smusso=.004)
    oro = metallo("oro", .12)
    a = verso_su([(-1.11, -.42), (1.11, -.42), (.96, .64), (-.96, .64)])
    sagomato([a, largo_(a, -.020)[::-1]], .004, oro, z, .001)
    piatta("MILÒ", ABRIL, 0, .310, z + .001, 1.50, .460, pittura("bordeaux", .02))
    piatta("riservato", GREAT, 0, -.070, z + .001, 1.00, .250, pittura("nero", .02), grasso=.006)
    piatta("cucina salentina", JOSEFINO, 0, -.310, z + .001, 1.40, .155, pittura("bosco", .02), peso=700)


@insegna("lecce_flancesco_staffieri")
def f():
    """Ottica: gli occhiali con le staffe al posto dei cerchi. Lo staffiere reggeva il cavallo; questo regge il naso."""
    strada((3.2, 1.6))
    ot, cu = metallo("ottone", .12, .05, .1), vero("brown_leather", .5, luce=1.0)
    for s in (-1, 1):
        cx = s * .780
        fu = [(cx + .600 * math.cos(t), .10 + .560 * math.sin(t)) for t in [math.pi * k / 30 for k in range(31)]]
        fu = fu + [(cx - .640, -.260), (cx - .600, -.340), (cx + .600, -.340), (cx + .640, -.260)]
        de = [(cx + .500 * math.cos(t), .10 + .455 * math.sin(t)) for t in [math.pi * k / 30 for k in range(31)]]
        de = de + [(cx - .530, -.220), (cx + .530, -.220)]
        sagomato([verso_su(fu), verso_su(de)[::-1]], .100, ot, .030, .030)
        sagomato([verso_su(largo_(verso_su(de), .006))], .020, liscio(tinta("#e9f2f0"), .05, 1., 0), .036, .003)
        sagomato([rett(.150, .250, .03)], .060, cu, .050, .012, cx, .625)
    tubo([(-.18, .20, .090), (0, .30, .100), (.18, .20, .090)], .034, ot)
    piatta("Flancesco", LOBSTER, -.780, .120, .057, .92, .250, pittura("marrone", .02))
    piatta("Staffieri", LOBSTER, .780, .120, .057, .88, .250, pittura("marrone", .02))
    sul_muro("occhiali · lenti", JOSEFINO, 0, -.570, 1.80, .230, pittura("bordeaux", .05), peso=700)


@insegna("lecce_i_ladini")
def f():
    """Ristorante: il sandalo del legionario, quarantaquattro di piede. I latini a Lecce ci sono venuti a piedi, e sono rimasti a pranzo."""
    strada((3.2, 1.6))
    cu, sc = vero("brown_leather", .5, luce=1.25), vero("brown_leather", .5, luce=.7)
    su = curva([(-1.40, -.10), (-1.20, .24), (-.60, .27), (.10, .20), (.70, .36), (1.24, .30), (1.44, -.04), (1.26, -.40), (.70, -.46), (.10, -.34), (-.60, -.38), (-1.20, -.38)], True, 9)
    sagomato([verso_su(su)], .060, sc, .012, .016)
    z = pannello(largo_(verso_su(su), -.050), cu, .030, .066, smusso=.010)
    cuciti(largo_(verso_su(su), -.085), corda_((.9, .84, .66)), z, .060, .006)
    ot = metallo("ottone", .15)
    for x in (.62, .88, 1.12):
        p = [(x - .10, -.47, .060), (x, -.30, z + .060), (x + .04, -.06, z + .090), (x, .18, z + .060), (x - .08, .38, .060)]
        for d in (-.030, .030):
            tubo([(u + d, v, w) for u, v, w in p], .026, sc)
        borchia(x + .04, -.06, z + .110, .040, ot)
    tubo([(.36, -.05, z + .020), (.62, -.05, z + .070), (1.20, -.05, z + .090)], .030, sc)
    for s in (-1, 1):
        tubo([(-1.20, s * .30 - .05, .060), (-1.24, s * .46, .050), (-1.00, s * .52, .045), (-.76, s * .30 - .05, .050)], .026, sc)
    piatta("I LATINI", CINZEL, -.480, -.050, z + .002, 1.46, .300, pittura("crema", .02), peso=900)
    sul_muro("cucina salentina", JOSEFINO, .360, -.620, 1.70, .200, pittura("bosco", .05), peso=700)


@insegna("lecce_il_bango")
def f():
    """Ristorante: il banco, sì, ma di pesci: tanti piccoli che si mettono d'accordo per sembrare uno grosso. Poi arriva il cuoco."""
    strada((3.2, 1.6))
    r = random.Random(4)
    co = [liscio(tinta(c), .18, .85, .02) for c in ("#2f7fa0", "#4b9fbd", "#1f5f80", "#7fc0d4")]
    def dentro_(x, y):
        return ((x + .22) / 1.16) ** 2 + (y / .60) ** 2 < 1 or (.80 < x < 1.40 and abs(y) < .16 + (x - .80) * .80)
    k = 0
    for i in range(22):
        for j in range(13):
            x, y = -1.36 + .130 * i + .065 * (j % 2), -.60 + .100 * j
            if not dentro_(x, y):
                continue
            x, y = x + r.uniform(-.015, .015), y + r.uniform(-.012, .012)
            m = co[r.randrange(4)]
            zz = .012 + .003 * (k % 9)
            sagomato([verso_su(spostata([(-.085, 0), (-.050, .028), (.010, .030), (.055, .008), (.090, .030), (.080, 0), (.090, -.030), (.055, -.008), (.010, -.030), (-.050, -.028)], x, y, r.uniform(-10, 10)))], .022, m, zz, .008)
            borchia(x - .052, y + .006, zz + .020, .007, liscio((.02, .02, .02), .1, .9, 0))
            k += 1
    sagomato([cerchio(.085, 40)], .030, liscio(col("bianco"), .2, .8, 0), .060, .010, -1.080, .160)
    sagomato([cerchio(.044, 30)], .008, liscio((.02, .02, .02), .1, .9, 0), .088, .003, -1.095, .160)
    zt = pannello(rett(1.36, .420, .20), liscio(tinta("#123f58"), .25, .7, .02), .030, .070, x=-.060, y=-.030, smusso=.010)
    piatta("Il Banco", LOBSTER, -.060, -.020, zt + .001, 1.14, .310, pittura("crema", .02))
    sul_muro("cucina salentina", JOSEFINO, .160, -.690, 1.50, .170, pittura("bordeaux", .05), peso=700)


@insegna("lecce_cocura")
def f():
    """Rosticceria: il cocco spaccato a metà, con la cannuccia e l'ombrellino. La cocura: una settimana, a pancia piena, lontano da tutti."""
    strada((3.2, 1.6))
    gu, po = granuloso((.34, .20, .10), (.18, .10, .05), 26, .030, .95), liscio(tinta("#fbf8ef"), .45, .5, .02)
    a = [(1.36 * math.cos(t), -.02 + .700 * math.sin(t)) for t in [math.pi + math.pi * k / 50 for k in range(51)]]
    sagomato([verso_su(a)], .130, gu, .012, .050)
    r = random.Random(3)
    for k in range(70):
        t = math.pi + math.pi * r.random()
        q = r.uniform(.94, 1.0)
        x, y = 1.34 * q * math.cos(t), -.02 + .690 * q * math.sin(t)
        tubo([(x, y, .07), (x + r.uniform(-.07, .07), max(-.76, y - r.uniform(.01, .05)), .06)], .004, liscio(tinta("#8a6238"), .9, 0, 0), morbido=False)
    z = pannello(ovale(1.380, .190, 90), po, .060, .100, y=-.010, smusso=.020)
    sagomato([ovale(1.200, .120, 80)], .006, liscio(tinta("#dff0ee"), .04, 1., 0), z, .002, 0, -.010)
    sagomato([verso_su([(.62, 0), (.70, 0), (1.02, .56), (1.30, .60), (1.30, .66), (.97, .64)])], .040, liscio(col("carminio"), .2, .8, .02), z + .004, .010)
    tubo([(-.76, 0, z + .01), (-.94, .62, z + .01)], .012, vero("oak_veneer_01", .3), morbido=False)
    cc = ("fucsia", "giallo", "petrolio", "arancio", "fucsia", "giallo")
    for k in range(6):
        t0, t1 = math.radians(196 - 30 * k), math.radians(196 - 30 * (k + 1))
        P = lambda t, q: (-.90 + .50 * q * math.cos(t + .0), .42 + .30 * q * math.sin(t))
        sagomato([verso_su([P(t0, 0), P(t0, 1), P((t0 + t1) / 2, .92), P(t1, 1)])], .014, liscio(col(cc[k]), .6, .3, .01), z + .020 + .001 * k, .003)
    scritta("COCURA", CHANGO, 0, -.370, .140, 1.62, .300, liscio(col("crema"), .3, .6, .02), d=.034, smusso=.006)
    sul_muro("pizze · rustici", JOSEFINO, .220, .560, 1.24, .180, pittura("bosco", .05), peso=700)
    sul_muro("panzerotti", JOSEFINO, .060, .320, .94, .170, pittura("bosco", .05), peso=700)


@insegna("lecce_valendina")
def f():
    """Abbigliamento: il tandem di san Valentino. Davanti pedala lei; dietro lui dice che pedala."""
    strada((3.2, 1.6))
    ro, ne, cr = liscio(col("carminio"), .12, .9, .02), liscio((.05, .05, .055), .6, .3, .02), metallo("cromo", .1)
    for x in (-1.080, 1.080):
        sagomato([cerchio(.370, 80), cerchio(.325, 70)[::-1]], .040, ne, .030, .014, x, -.380)
        sagomato([cerchio(.328, 70), cerchio(.310, 70)[::-1]], .030, cr, .034, .004, x, -.380)
        for k in range(14):
            t = math.pi * k / 7
            tubo([(x, -.380, .050), (x + .315 * math.cos(t), -.380 + .315 * math.sin(t), .050)], .0045, cr, morbido=False)
        borchia(x, -.380, .060, .040, cr)
    T = lambda *p: tubo([(x, y, .070) for x, y in p], .030, ro, morbido=False)
    T((-1.08, -.38), (-.62, -.40), (.34, -.40)); T((-1.08, -.38), (-.78, .16)); T((-.62, -.40), (-.80, .22)); T((.34, -.40), (.14, .22))
    T((1.08, -.38), (.86, .30)); T((.34, -.40), (.88, .14))
    a = verso_su([(-.80, .17), (.88, .17), (.83, -.17), (.28, -.17), (-.70, -.17)])
    z = pannello(raccorda(a + [a[0]], .03)[:-1], ro, .040, .070, smusso=.010)
    for x, y in ((-.82, .28), (.12, .28)):
        sagomato([verso_su(curva([(x - .15, y + .02), (x - .13, y + .09), (x + .02, y + .06), (x + .17, y + .05), (x + .17, y + .01), (x, y - .01)], True, 6))], .070, liscio(col("marrone"), .5, .4, .02), .050, .020)
    for x, y in ((-.14, .26), (.84, .28)):
        tubo([(x, y - .10, .075), (x - .02, y + .12, .080), (x + .10, y + .18, .090), (x + .20, y + .12, .100), (x + .12, y + .04, .100)], .020, cr)
    for x in (-.62, .34):
        sagomato([cerchio(.085, 30), cerchio(.050, 24)[::-1]], .020, cr, .104, .005, x, -.40)
    tubo([(-.62, -.49, .110), (.34, -.49, .110)], .008, ne, morbido=False)
    piatta("Valendina", LOBSTER, .060, .005, z + .001, 1.32, .270, pittura("crema", .02))
    def cuore(x, y, q):
        return verso_su([(x + q * .062 * 16 * math.sin(t) ** 3 / 1., y + q * .062 * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t))) for t in [2 * math.pi * k / 40 for k in range(40)]])
    for x, y, q in ((-1.20, .30, .14), (-1.36, .54, .10), (-1.14, .68, .07)):
        sagomato([cuore(x, y, q)], .030, liscio(col("fucsia"), .2, .8, 0), .012, .012)
    sul_muro("moda donna · uomo", JOSEFINO, .200, .640, 1.90, .200, pittura("bordeaux", .05), peso=700)


@insegna("lecce_bomasciana")
def f():
    """Caffè: le montagne russe dell'umore. La bona sciana sta in cima, e il carrello è una tazzina. Dopo il caffè si scende piano."""
    strada((3.2, 1.6))
    le, ro = vero("coated_pine_02", .5, luce=.95), liscio(col("carminio"), .2, .8, .02)
    pts = [(-1.46, -.34), (-1.20, -.42), (-.90, -.10), (-.56, .30), (-.20, .36), (.14, .02), (.42, -.30), (.74, -.20), (1.02, .02), (1.24, -.10), (1.46, -.36)]
    p = curva(pts, False, 9)
    for d, zz in ((.030, .100), (-.030, .100)):
        tubo([(x, y + d, zz) for x, y in p], .016, ro)
    for k in range(0, len(p), 4):
        x, y = p[k]
        tubo([(x, y - .03, .060), (x, -.47, .060)], .016, le, morbido=False)
    for k in range(0, len(p) - 4, 4):
        x0, y0 = p[k]; x1, y1 = p[k + 4]
        tubo([(x0, -.46, .045), (x1, y1 - .05, .045)], .010, le, morbido=False)
    z = pannello(rett(2.94, .300, .03), liscio(col("petrolio"), .3, .6, .02), .060, .020, y=-.610, smusso=.014)
    piatta("caffè · cornetti · pasticciotti", JOSEFINO, 0, -.610, z + .001, 2.50, .175, pittura("crema", .02), peso=700)
    bi = liscio(tinta("#fbf7ec"), .1, .9, .02)
    cx, cy = -.380, .400
    sagomato([verso_su(curva([(cx - .24, cy + .28), (cx - .22, cy + .08), (cx - .12, cy + .01), (cx + .12, cy + .01), (cx + .22, cy + .08), (cx + .24, cy + .28)], False, 6))], .110, bi, .070, .030)
    sagomato([ovale(.240, .034, 40)], .020, liscio(tinta("#3a1e10"), .2, .8, 0), .176, .004, cx, cy + .280)
    tubo([(cx - .22, cy + .22, .12), (cx - .36, cy + .20, .12), (cx - .32, cy + .08, .12), (cx - .18, cy + .08, .12)], .022, bi)
    for s in (-1, 1):
        borchia(cx + s * .12, cy - .01, .150, .045, liscio((.05, .05, .055), .4, .5, 0))
    tubo([(cx - .07, cy + .15, .184), (cx, cy + .10, .186), (cx + .07, cy + .15, .184)], .010, ro)
    scritta("Bona", LOBSTER, .440, .560, .012, 1.00, .360, liscio(col("carminio"), .2, .7, .04), d=.042, smusso=.007)
    scritta("Sciana", LOBSTER, .900, .230, .012, 1.10, .310, liscio(col("petrolio"), .2, .7, .04), d=.042, smusso=.007)


@insegna("lecce_gianmilo")
def f():
    """Caffè: il gianduiotto incartato d'oro, che pare una barchetta rovesciata. Gianmilò ne offre uno col caffè: il secondo si paga."""
    strada((3.2, 1.5))
    oro = metallo("oro", .22, .08, .25)
    a = curva([(-1.30, -.34), (-1.16, .06), (-.72, .46), (.0, .58), (.72, .46), (1.16, .06), (1.30, -.34)], False, 8)
    z = pannello(verso_su(raccorda(a + [a[0]], .03)[:-1]), oro, .150, .012, smusso=.030)
    for s in (-1, 1):
        q = [(s * 1.20, -.34), (s * 1.18, -.04), (s * 1.30, .06), (s * 1.28, -.06), (s * 1.44, -.02), (s * 1.38, -.14), (s * 1.47, -.24), (s * 1.38, -.34)]
        sagomato([verso_su(q)], .050, oro, .014, .010)
    sagomato([rett(2.560, .085, .02)], .160, oro, .012, .012, 0, -.305)
    r = random.Random(8)
    for k in range(16):
        x = r.choice((-1, 1)) * r.uniform(.84, 1.10)
        y = r.uniform(-.28, .0)
        tubo([(x, y, z - .030), (x + r.uniform(-.08, .08), y + r.uniform(.05, .14), z - .034)], .006, metallo("ottone", .3), morbido=False)
    f_ = verso_su([(-.86, -.335), (.86, -.335), (.80, .24), (-.80, .24)])
    zf = pannello(f_, liscio(col("marrone"), .35, .6, .02), .006, z, smusso=.002)
    sagomato([largo_(f_, -.025), largo_(f_, -.037)[::-1]], .001, pittura("giallo", .02), zf, .0002)
    piatta("Gianmilò", LOBSTER, 0, -.040, zf + .001, 1.40, .370, pittura("crema", .02))
    sul_muro("caffè · cornetti · pasticciotti", JOSEFINO, 0, -.580, 2.50, .200, pittura("bordeaux", .05), peso=700)


@insegna("lecce_tito_schiba")
def f():
    """Tabaccheria: il leggio del tenore, con lo spartito aperto. Le note sono sigari e sigarette: il do di petto viene dopo, con la tosse."""
    strada((3.2, 1.6))
    ne = liscio((.05, .05, .055), .35, .6, .02)
    tubo([(0, -.40, .030), (0, -.76, .030)], .040, ne, morbido=False)
    sagomato([rett(2.94, .070, .03)], .120, ne, .012, .020, 0, -.500)
    ca = liscio(tinta("#f8f1dc"), .8, .15, .03)
    for s in (-1, 1):
        a = curva([(0, -.460), (s * .50, -.400), (s * 1.00, -.420), (s * 1.42, -.460)], False, 8)[::1] + curva([(s * 1.42, .680), (s * 1.00, .735), (s * .50, .745), (0, .680)], False, 8)
        sagomato([verso_su([(x, y) for x, y in a])], .040, ca, .030, .008)
    z = .071
    li = liscio((.10, .09, .08), .9, 0, 0)
    sagomato([rett(.010, 1.10, .002)], .002, liscio(tinta("#b9ab88"), .9, 0, 0), z, .0005, 0, .120)
    for s in (-1, 1):
        for k in range(5):
            sagomato([rett(1.240, .006, .001)], .001, li, z, .0002, s * .710, .640 - .055 * k)
    bi, fi, si = liscio(col("bianco"), .6, .3, 0), liscio(tinta("#d98a3a"), .7, .2, 0), liscio(tinta("#5a3218"), .8, .1, .02)
    for k, (x, y) in enumerate(((-1.20, .44), (-.94, .50), (-.68, .555), (-.42, .47), (-.18, .53), (.22, .55), (.48, .46), (.74, .50), (1.00, .44), (1.24, .53))):
        sagomato([spostata(ovale(.046, .032, 24), x, y, 20)], .010, li, z + .002, .002)
        tubo([(x + .040, y + .01, z + .008), (x + .040, y + .07, z + .008)], .012, fi, morbido=False)
        tubo([(x + .040, y + .07, z + .008), (x + .040, y + .20, z + .008)], .012, bi if k % 3 else si, morbido=False)
    piatta("TITO", ABRIL, -.710, .090, z + .001, 1.00, .380, pittura("bordeaux", .02))
    piatta("SCHIBA", ABRIL, .710, .090, z + .001, 1.20, .340, pittura("bordeaux", .02))
    piatta("sali e", JOSEFINO, -.710, -.270, z + .001, .60, .180, pittura("petrolio", .02), peso=700)
    piatta("tabacchi", JOSEFINO, .710, -.270, z + .001, .84, .180, pittura("petrolio", .02), peso=700)


@insegna("lecce_too_much_blunch_cafe")
def f():
    """Ristorante: la pila di pancake, che è già troppa a occhio. Il brunch è la colazione di chi si è alzato per pranzo."""
    strada((3.2, 1.6))
    bo, me = liscio(tinta("#d9963f"), .6, .35, .03), liscio(tinta("#f6d79a"), .7, .2, .02)
    sagomato([ovale(1.440, .085, 90)], .080, liscio(tinta("#8fc4cc"), .1, .9, .02), .012, .030, 0, -.680)
    r = random.Random(6)
    for k in range(5):
        y = -.535 + .215 * k
        x = r.uniform(-.04, .04)
        sagomato([rett(2.44, .190, .092)], .130, bo, .020, .045, x, y)
        pannello(rett(2.34, .110, .050), me, .010, .146, x=x, y=y, smusso=.004)
    su = curva([(-1.10, .42), (-.80, .50), (0, .53), (.80, .50), (1.10, .42), (1.12, .22), (1.00, .02), (.90, .22), (.72, .24), (.62, .30), (-.50, .30), (-.66, .24), (-.76, -.26), (-.88, .20), (-1.02, .26)], True, 7)
    sagomato([verso_su(su)], .020, liscio(tinta("#8a3a10"), .05, 1., 0), .152, .010)
    pannello(rett(.300, .190, .03), liscio(tinta("#ffe57a"), .3, .6, .02), .120, .060, x=-.100, y=.600, gradi=-6, smusso=.024)
    zt = pannello(rett(1.56, .640, .06), liscio(col("bordeaux"), .3, .6, .02), .020, .164, x=.100, y=-.130, smusso=.008)
    piatta("SO MUCH", TITAN, .100, .020, zt + .001, 1.20, .210, pittura("crema", .02))
    piatta("BRUNCH CAFÉ", TITAN, .100, -.270, zt + .001, 1.40, .190, pittura("giallo", .02))
    sul_muro("cucina", JOSEFINO, -.900, .660, .74, .170, pittura("bosco", .05), peso=700)
    sul_muro("salentina", JOSEFINO, .820, .660, .92, .170, pittura("bosco", .05), peso=700)


@insegna("lecce_con_cotdura")
def f():
    """Pescheria: il pesce in crosta di sale, col martelletto per romperla. Di crudo, qui, c'è solo il conto."""
    strada((3.2, 1.6))
    sa = granuloso((.97, .96, .94), (.80, .80, .79), 34, .024, .85)
    a = [(-.14 + 1.300 * math.cos(t) * (1 + .010 * math.sin(7 * t)), .060 + .600 * math.sin(t) * (1 + .020 * math.sin(5 * t))) for t in [2 * math.pi * k / 90 for k in range(90)]]
    z = pannello(verso_su(a), sa, .120, .030, smusso=.050)
    sagomato([rett(2.80, .100, .04)], .080, metallo("rame", .18, .1, .2), .012, .024, -.040, -.520)
    pe = liscio(tinta("#5f8fa3"), .15, .85, .03)
    co = curva([(-1.16, .06), (-.94, .26), (-.50, .36), (.10, .30), (.56, .12), (.80, .28), (.96, .32), (.88, .06), (.96, -.20), (.80, -.16), (.56, .0), (.10, -.18), (-.50, -.24), (-.94, -.14)], True, 7)
    sagomato([verso_su(largo_(verso_su(co), .040))], .006, liscio(tinta("#b9b6ae"), .9, 0, 0), z - .003, .002)
    zp = pannello(verso_su(co), pe, .030, z, smusso=.014)
    sagomato([cerchio(.050, 30)], .008, liscio(col("bianco"), .1, .9, 0), zp - .002, .002, -.940, .120)
    sagomato([cerchio(.026, 20)], .004, liscio((.02, .02, .02), .05, 1., 0), zp + .006, .001, -.940, .120)
    tubo([(-.74, .26, zp), (-.68, .06, zp + .002), (-.74, -.14, zp)], .008, liscio(tinta("#2f5563"), .5, .4, 0))
    piatta("CON COTTURA", LILITA, -.080, .060, zp + .002, 1.12, .190, pittura("crema", .02))
    r = random.Random(2)
    for k in range(7):
        x, y = 1.20 + r.uniform(-.06, .16), -.20 + r.uniform(-.24, .10)
        sagomato([[(x + r.uniform(.03, .06) * math.cos(t), y + r.uniform(.03, .05) * math.sin(t)) for t in [2 * math.pi * j / 6 for j in range(6)]]], .040, sa, .014, .008)
    tubo([(1.02, .30, .190), (1.44, .70, .150)], .028, vero("oak_veneer_01", .4, luce=.9), morbido=False)
    pannello(rett(.140, .300, .03), vero("dark_wood", .5, luce=1.2), .100, .140, x=1.060, y=.340, gradi=44, smusso=.020)
    sul_muro("cucina salentina", JOSEFINO, 0, -.675, 1.60, .165, pittura("bordeaux", .05), peso=700)


@insegna("lecce_rivoli_caffe_e_fornelli")
def f():
    """Ristorante: l'accendigas lungo, quello che fa tac tac tac. Al quarto colpo si prendono i fiammiferi."""
    strada((3.2, 1.6))
    bi, ro = liscio(tinta("#f4efe2"), .2, .8, .02), liscio(col("carminio"), .2, .8, .02)
    z = pannello(rett(1.960, .480, .16), bi, .120, .012, x=-.480, y=.300, smusso=.040)
    sagomato([rett(.300, .110, .04)], .090, ro, .026, .024, -1.000, .570)
    sagomato([cerchio(.090, 40), cerchio(.055, 30)[::-1]], .030, bi, .050, .010, -1.400 + .020, .300 - .290)
    al = metallo("alluminio", .12)
    sagomato([rett(.760, .110, .03)], .080, al, .030, .030, .880, .300)
    sagomato([rett(.110, .170, .03)], .100, al, .022, .030, 1.250, .300)
    f_ = [(0, .30), (-.10, .08), (-.24, .14), (-.15, -.02), (-.28, -.12), (-.10, -.10), (0, -.28), (.10, -.10), (.28, -.12), (.15, -.02), (.24, .14), (.10, .08)]
    sagomato([verso_su([(1.320 + .5 * x, .300 + .62 * y) for x, y in f_])], .030, liscio(col("giallo"), .3, .5, 0), .120, .006)
    piatta("RIVOLI", LIMELIGHT, -.480, .300, z + .002, 1.50, .320, pittura("carminio", .02), grasso=.006)
    sul_muro("Caffè", LOBSTER, -.560, -.180, .80, .260, pittura("marrone", .05))
    sul_muro("e Fornelli", LOBSTER, .480, -.180, 1.14, .260, pittura("marrone", .05))
    sul_muro("cucina salentina", JOSEFINO, 0, -.560, 1.90, .200, pittura("bosco", .05), peso=700)


@insegna("lecce_viale_vittorio")
def f():
    """Abbigliamento: il tappeto rosso srotolato per il viale, coi cordoni ai lati. Si passa uno alla volta, e si saluta."""
    strada((3.2, 1.6))
    ro = stoffa(tinta("#a3182b"), .5, .03)
    a = verso_su([(-1.06, .440), (1.06, .440), (1.44, -.600), (-1.44, -.600)])
    z = pannello(a, ro, .024, .012, smusso=.006)
    oro = metallo("oro", .12)
    sagomato([largo_(a, -.045), largo_(a, -.070)[::-1]], .002, pittura("giallo", .03), z, .0005)
    sagomato([rett(2.24, .200, .095)], .170, ro, .016, .080, 0, .480)
    for s in (-1, 1):
        sagomato([ovale(.070, .100, 40)], .150, liscio(tinta("#7c1020"), .9, .1, .02), .024, .010, s * 1.110, .480)
        q = [(s * 1.110 + .062 * (1 - k / 40) * math.cos(.55 * k), .480 + .088 * (1 - k / 40) * math.sin(.55 * k), .176) for k in range(38)]
        tubo(q, .005, pittura("giallo", .02))
        x = s * 1.380
        tubo([(x, -.10, .070), (x, .62, .070)], .026, oro, morbido=False)
        borchia(x, .660, .070, .050, oro)
        sagomato([rett(.180, .040, .015)], .100, oro, .020, .012, x, -.110)
    piatta("VIALE", YESEVA, 0, .180, z + .001, 1.10, .250, pittura("crema", .02))
    piatta("VITTORIO", YESEVA, 0, -.130, z + .001, 1.90, .290, pittura("giallo", .02))
    piatta("moda donna · uomo", JOSEFINO, 0, -.430, z + .001, 1.90, .175, pittura("crema", .02), peso=700)


@insegna("lecce_crisdallo")
def f():
    """Caffè: il cristallo di neve, unico al mondo come dicono. A Lecce se ne vede uno ogni vent'anni, quindi s'è fatto l'insegna."""
    strada((3.2, 1.6))
    gh = liscio(tinta("#bfe3ee"), .05, .98, 0)
    cx, cy = -.800, 0
    for k in range(6):
        t = math.radians(60 * k + 30)
        sagomato([spostata(rett(.720, .060, .012), cx + .355 * math.cos(t), cy + .355 * math.sin(t), 60 * k + 30)], .050, gh, .024 + .0005 * k, .018)
        for d, l in ((.30, .17), (.46, .22), (.60, .12)):
            for s in (-1, 1):
                x, y = cx + d * math.cos(t), cy + d * math.sin(t)
                u = t + s * math.radians(60)
                sagomato([spostata(rett(l, .042, .010), x + l * .46 * math.cos(u), y + l * .46 * math.sin(u), math.degrees(u))], .040, gh, .026 + .0004 * k, .014)
    sagomato([poligono(6, .170, 30)], .070, gh, .026, .024, cx, cy)
    sagomato([ovale(.060, .084, 30)], .024, liscio(tinta("#5a2d16"), .2, .8, .02), .094, .010, cx, cy, -20)
    tubo([(cx - .025, cy - .07, .119), (cx + .010, cy, .121), (cx + .025, cy + .07, .119)], .006, liscio(tinta("#2a130a"), .5, .3, 0))
    scritta("Cristallo", LOBSTER, .700, .260, .012, 1.50, .420, liscio(tinta("#1f6f9a"), .2, .7, .04), d=.042, smusso=.007)
    sul_muro("caffè · cornetti", JOSEFINO, .720, -.220, 1.44, .210, pittura("bordeaux", .05), peso=700)
    sul_muro("pasticciotti", JOSEFINO, .720, -.480, 1.10, .200, pittura("bordeaux", .05), peso=700)


@insegna("lecce_d_ds")
def f():
    """Tabaccheria: il dado da venti dei giochi di ruolo. Chiedere un pacchetto senza dire la marca: serve almeno quindici."""
    strada((3.2, 1.6))
    cx, cy, R = -.780, 0, .730
    E_ = [(cx + R * math.cos(math.radians(90 + 60 * k)), cy + R * math.sin(math.radians(90 + 60 * k))) for k in range(6)]
    I_ = [(cx + .430 * math.cos(math.radians(90 + 120 * k)), cy + .430 * math.sin(math.radians(90 + 120 * k))) for k in range(3)]
    tr = [(I_[0], I_[1], I_[2], "#a81e34"), (E_[0], E_[1], I_[0], "#c5364c"), (E_[0], I_[0], E_[5], "#8f1529"), (E_[1], I_[1], I_[0], "#b62941"), (E_[5], I_[0], I_[2], "#7f1224"),
          (E_[1], E_[2], I_[1], "#9c1a30"), (E_[2], E_[3], I_[1], "#7a1022"), (E_[3], I_[2], I_[1], "#8c1427"), (E_[3], E_[4], I_[2], "#690d1c"), (E_[4], E_[5], I_[2], "#74101f")]
    sagomato([verso_su(E_)], .100, liscio(tinta("#5a0a18"), .2, .8, .02), .012, .012)
    oro = metallo("oro", .12)
    for a, b, c, t in tr:
        sagomato([verso_su([a, b, c])], .012, liscio(tinta(t), .08, .95, .01), .110, .004)
        for p, q in ((a, b), (b, c), (c, a)):
            tubo([(*p, .122), (*q, .122)], .008, oro, morbido=False)
    piatta("20", CINZEL, cx, cy - .030, .124, .360, .270, pittura("giallo", .02), peso=900)
    scritta("D&DS", ALFA, .740, .240, .012, 1.36, .440, liscio(col("petrolio"), .2, .7, .04), d=.042, smusso=.007)
    sul_muro("sali e tabacchi", JOSEFINO, .740, -.200, 1.40, .200, pittura("bordeaux", .05), peso=700)
    for k, (x, c) in enumerate(((.30, "crema"), (.60, "verde"), (.90, "arancio"), (1.20, "viola"))):
        sagomato([poligono(3 + k, .110, 90)], .060, liscio(col(c), .1, .9, 0), .012, .022, x, -.540)


costruisci_tutte()
